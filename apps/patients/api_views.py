from rest_framework import viewsets

from .models import Patient
from .serializers import PatientSerializer


class PatientViewSet(viewsets.ModelViewSet):
    """Pacientes da clínica."""

    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
    search_fields = ['name', 'cpf', 'email', 'health_insurance']
    filterset_fields = ['sex', 'health_insurance']
    ordering_fields = ['name', 'birth_date']
