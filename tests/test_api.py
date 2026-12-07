"""Testes da API REST do VitaCare.

Rodam em SQLite (TNS_NAME vazio ou USE_SQLITE=True): python manage.py test tests
"""
from datetime import date

from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from cids.models import Cid
from consults.models import Consult
from doctors.models import Doctor
from medicalhistories.models import MedicalHistory
from medications.models import Medication
from patients.models import Patient
from prescriptions.models import Prescription


class AuthTests(APITestCase):
    """A API só responde com token válido."""

    def setUp(self):
        self.user = User.objects.create_user('recepcao', password='senha-forte-123')

    def test_sem_token_responde_401(self):
        response = self.client.get('/api/patients/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_token_invalido_responde_401(self):
        self.client.credentials(HTTP_AUTHORIZATION='Token token-que-nao-existe')
        response = self.client.get('/api/patients/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_login_devolve_token(self):
        response = self.client.post(
            '/token-autenticacao/',
            {'username': 'recepcao', 'password': 'senha-forte-123'},
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['token'], Token.objects.get(user=self.user).key)

    def test_login_com_senha_errada_responde_400(self):
        response = self.client.post(
            '/token-autenticacao/',
            {'username': 'recepcao', 'password': 'errada'},
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)


class AuthenticatedAPITestCase(APITestCase):
    """Base: cliente já autenticado e alguns registros prontos."""

    def setUp(self):
        user = User.objects.create_user('medico', password='senha-forte-123')
        token = Token.objects.create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {token.key}')

        self.history = MedicalHistory.objects.create(
            patient_name='Ana Souza', allergies='Dipirona', family_history='Diabetes'
        )
        self.patient = Patient.objects.create(
            name='Ana Souza', cpf='111.222.333-44', birth_date=date(1990, 5, 20),
            email='ana@example.com', sex='F', allergies=self.history,
            emergency_contact='Carlos (51) 99999-0000', health_insurance='Unimed',
        )
        self.doctor = Doctor.objects.create(
            name='Bruno Lima', cpf='555.666.777-88', birth_date=date(1980, 1, 10),
            email='bruno@example.com', sex='M', crm='CRM-RS 12345', specialty='Cardiologia',
        )
        self.cid = Cid.objects.create(name='I10', description='Hipertensão essencial')
        self.medication = Medication.objects.create(medication='Losartana 50mg', brand='Genérico')


class CrudTests(AuthenticatedAPITestCase):
    def test_cria_lista_edita_e_exclui_cid(self):
        response = self.client.post('/api/cids/', {'name': 'E11', 'description': 'Diabetes tipo 2'}, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        cid_id = response.data['id']

        response = self.client.get('/api/cids/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

        response = self.client.patch(f'/api/cids/{cid_id}/', {'description': 'Diabetes mellitus tipo 2'}, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['description'], 'Diabetes mellitus tipo 2')

        response = self.client.delete(f'/api/cids/{cid_id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Cid.objects.filter(id=cid_id).exists())

    def test_cria_paciente(self):
        response = self.client.post('/api/patients/', {
            'name': 'João Pereira', 'cpf': '999.888.777-66', 'birth_date': '2000-03-15',
            'email': 'joao@example.com', 'sex': 'M', 'allergies': None,
            'emergency_contact': 'Maria (51) 98888-1111', 'health_insurance': 'Particular',
        }, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Patient.objects.count(), 2)

    def test_crm_duplicado_e_recusado(self):
        response = self.client.post('/api/doctors/', {
            'name': 'Outro Médico', 'cpf': '123.123.123-12', 'birth_date': '1975-07-07',
            'email': 'outro@example.com', 'sex': 'M', 'crm': 'CRM-RS 12345', 'specialty': 'Clínica geral',
        }, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('crm', response.data)

    def test_email_invalido_e_recusado(self):
        response = self.client.post('/api/patients/', {
            'name': 'Teste', 'cpf': '000.000.000-00', 'birth_date': '2000-01-01',
            'email': 'nao-e-email', 'sex': 'O',
            'emergency_contact': 'x', 'health_insurance': 'x',
        }, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('email', response.data)


class ConsultFlowTests(AuthenticatedAPITestCase):
    """Fluxo completo: consulta com CID, exame e receita com medicamento."""

    def test_fluxo_da_consulta(self):
        response = self.client.post('/api/consults/', {
            'patient': self.patient.id, 'doctor': self.doctor.id, 'cid': [self.cid.id],
            'appointment_date': '2026-11-27T09:30:00-03:00', 'anamnesis': 'Pressão alta',
        }, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        consult_id = response.data['id']
        self.assertEqual(response.data['status'], 'AG')
        self.assertEqual(response.data['cid'], [self.cid.id])
        self.assertEqual(response.data['patient_name'], str(self.patient))

        response = self.client.post('/api/exams/', {
            'consult': consult_id, 'exam_type': 'Eletrocardiograma',
        }, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['status'], 'SO')

        response = self.client.post('/api/prescriptions/', {
            'consult': consult_id, 'patient': self.patient.id, 'doctor': self.doctor.id,
            'instructions': 'Tomar após o café',
        }, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        prescription_id = response.data['id']

        response = self.client.post('/api/prescriptionitems/', {
            'prescription': prescription_id, 'medication': self.medication.id,
            'quantity': '30 comprimidos', 'dosage': '50mg', 'frequency': '1x ao dia', 'duration': '30 dias',
        }, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Prescription.objects.get(id=prescription_id).items.count(), 1)

        # excluir a consulta apaga em cascata o exame e a receita
        response = self.client.delete(f'/api/consults/{consult_id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Consult.objects.exists())
        self.assertFalse(Prescription.objects.exists())


class QueryTests(AuthenticatedAPITestCase):
    def test_busca_por_nome(self):
        response = self.client.get('/api/doctors/', {'search': 'cardio'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

        response = self.client.get('/api/doctors/', {'search': 'pediatria'})
        self.assertEqual(len(response.data), 0)

    def test_lista_sem_limit_vem_inteira(self):
        response = self.client.get('/api/cids/')
        self.assertIsInstance(response.data, list)

    def test_paginacao_com_limit(self):
        Cid.objects.create(name='J45', description='Asma')
        response = self.client.get('/api/cids/', {'limit': 1})
        self.assertEqual(response.data['count'], 2)
        self.assertEqual(len(response.data['results']), 1)
        self.assertIsNotNone(response.data['next'])


class DocsAndWebTests(APITestCase):
    def test_schema_openapi_e_publico(self):
        response = self.client.get(reverse('schema'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_telas_web_exigem_login(self):
        response = self.client.get('/pacientes/listar/')
        self.assertEqual(response.status_code, status.HTTP_302_FOUND)
        self.assertIn('/admin/login/', response['Location'])
