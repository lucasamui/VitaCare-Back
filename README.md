# VitaCare - API (Back-end)

[![CI](https://github.com/lucasamui/VitaCare-Back/actions/workflows/ci.yml/badge.svg)](https://github.com/lucasamui/VitaCare-Back/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.12+-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.2-092E20?logo=django&logoColor=white)
![DRF](https://img.shields.io/badge/DRF-3.17-A30000)
![Oracle](https://img.shields.io/badge/Oracle-Autonomous_DB-F80000?logo=oracle&logoColor=white)
![Licença](https://img.shields.io/badge/licen%C3%A7a-MIT-blue)

API REST de um sistema de gestão de clínica médica: pacientes, médicos, consultas com diagnóstico CID-10, exames e receitas. Ela é consumida pelo app mobile **[VitaCare-Front](https://github.com/lucasamui/VitaCare-Front)** (React Native + Expo) e também tem telas web próprias feitas com templates do Django.

> Projeto acadêmico desenvolvido em dupla na faculdade, a partir dos roteiros da disciplina. Depois da entrega, foi evoluído com testes automatizados, integração contínua, documentação OpenAPI, filtros na API e configuração de deploy.

## Destaques técnicos

- **API REST completa** com Django REST Framework (`ModelViewSet` + `DefaultRouter`): CRUD de 9 recursos.
- **Autenticação por token** (`/token-autenticacao/`): toda rota da API exige `Authorization: Token ...`.
- **Documentação interativa** gerada automaticamente (OpenAPI 3 com drf-spectacular): Swagger em `/api/docs/` e ReDoc em `/api/redoc/`.
- **Busca, filtros, ordenação e paginação** em todas as listas (`?search=`, `?status=`, `?ordering=`, `?limit=&offset=`).
- **Herança de models**: `Patient` e `Doctor` herdam de `Person` (herança multi-tabela).
- **Relacionamentos variados**: N:N (consulta x CID), 1:N (receita x itens) e exclusão em cascata.
- **Consultas otimizadas** com `select_related` e `prefetch_related` para evitar o problema N+1.
- **Banco Oracle Autonomous Database** na nuvem (conexão via Wallet, mTLS), com **SQLite** automático quando o Oracle não está configurado (desenvolvimento rápido e CI).
- **Testes automatizados** da API (autenticação, CRUD, validações, fluxo completo de consulta, busca e paginação).
- **CI no GitHub Actions**: lint com Ruff, checagem de migrations e testes a cada push.
- **Pronto para deploy**: Gunicorn, WhiteNoise, variáveis de ambiente e `render.yaml`.
- **Painel admin** configurado (listas, busca, filtros e itens da receita na mesma tela).

## Tecnologias

| Tecnologia | Uso |
|---|---|
| Python 3.12+ / Django 5.2 | Linguagem, framework web e ORM |
| Django REST Framework 3.17 | API REST |
| drf-spectacular | Documentação OpenAPI (Swagger e ReDoc) |
| django-filter | Filtros por campo na API |
| django-cors-headers | Acesso do app (Expo web e celular) |
| oracledb (thin mode) | Driver do Oracle, sem Instant Client |
| python-decouple | Configuração por variáveis de ambiente |
| Gunicorn + WhiteNoise | Servidor e arquivos estáticos em produção |
| Ruff + GitHub Actions | Lint e integração contínua |

## Modelo de dados

```mermaid
classDiagram
    Person <|-- Patient
    Person <|-- Doctor
    MedicalHistory "0..1" <-- Patient
    Patient "1" <-- "*" Consult
    Doctor "1" <-- "*" Consult
    Consult "*" --> "*" Cid
    Consult "1" <-- "*" Exam
    Consult "1" <-- "*" Prescription
    Prescription "1" <-- "*" PrescriptionItem
    Medication "1" <-- "*" PrescriptionItem

    class Person {
        name
        cpf (único)
        birth_date
        email
        sex
    }
    class Patient {
        emergency_contact
        health_insurance
    }
    class Doctor {
        crm (único)
        specialty
    }
    class Consult {
        appointment_date
        anamnesis
        status
    }
    class Exam {
        exam_type
        status
        request_date
    }
    class Prescription {
        issue_date
        instructions
    }
    class PrescriptionItem {
        quantity
        dosage
        frequency
        duration
    }
```

O diagrama de classes completo está em [`Diagrama-de-Classe.png`](Diagrama-de-Classe.png).

## Como rodar

```bash
# 1. criar e ativar o ambiente
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # macOS / Linux

# 2. instalar as dependências
pip install -r requirements.txt

# 3. configurar o .env (copie o modelo e preencha)
copy .env.example .env        # Windows
cp .env.example .env          # macOS / Linux

# 4. criar as tabelas e o usuário admin
python manage.py migrate
python manage.py createsuperuser

# 5. subir o servidor
python manage.py runserver
```

- Telas web: `http://localhost:8000` (pedem login; use o usuário criado no passo 4)
- Admin: `http://localhost:8000/admin/`
- Documentação da API: `http://localhost:8000/api/docs/`

> **Rodar sem o Oracle:** deixe `TNS_NAME` vazio no `.env` (ou defina `USE_SQLITE=True`) e o projeto usa SQLite (`db.sqlite3`), sem precisar da Wallet.

Para usar o app no celular (Expo Go), suba o servidor aberto para a rede local:

```bash
python manage.py runserver 0.0.0.0:8000
```

### Variáveis do `.env`

| Variável | Descrição |
|---|---|
| `SECRET_KEY` | chave secreta do Django |
| `DEBUG` | `True` em desenvolvimento, `False` em produção |
| `TNS_NAME` | nome terminado em `_high` no `tnsnames.ora` da Wallet (vazio = SQLite) |
| `USE_SQLITE` | `True` força o SQLite mesmo com o Oracle configurado |
| `DB_USER` / `DB_PASSWORD` | usuário e senha do banco Oracle |
| `TNS_ADMIN` | pasta da Wallet (vazio = pasta `Wallet_*` ao lado do `manage.py`) |
| `WALLET_PASSWORD` | senha definida ao baixar a Wallet |
| `ALLOWED_HOSTS` | produção: domínios aceitos, separados por vírgula |
| `CSRF_TRUSTED_ORIGINS` | produção: origens HTTPS do admin |
| `CORS_ALLOWED_ORIGINS` | produção: endereço do front-end |

## API REST

Base: `http://localhost:8000/api/`

| Endpoint | Recurso | Busca (`?search=`) | Filtros |
|----------|---------|---|---|
| `/api/patients/` | Pacientes | nome, CPF, e-mail, convênio | `sex`, `health_insurance` |
| `/api/doctors/` | Médicos | nome, CRM, especialidade | `specialty` |
| `/api/consults/` | Consultas | paciente, médico | `status`, `patient`, `doctor` |
| `/api/exams/` | Exames | tipo | `status`, `consult` |
| `/api/prescriptions/` | Receitas | paciente, médico | `patient`, `doctor`, `consult` |
| `/api/prescriptionitems/` | Itens de receita | medicamento, dosagem | `prescription`, `medication` |
| `/api/cids/` | CIDs | código | |
| `/api/medications/` | Medicamentos | nome, marca | |
| `/api/medicalhistories/` | Históricos médicos | paciente | |

Todos aceitam `GET`, `POST`, `PUT`, `PATCH` e `DELETE`. A lista completa de campos está no Swagger (`/api/docs/`).

### Exemplo

```bash
# 1. login: troca usuário e senha pelo token
curl -X POST http://localhost:8000/token-autenticacao/ \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "sua-senha"}'
# {"token": "9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b"}

# 2. buscar médicos de cardiologia
curl "http://localhost:8000/api/doctors/?search=cardio" \
  -H "Authorization: Token 9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b"
```

```json
[
  {
    "id": 3,
    "name": "Bruno Lima",
    "cpf": "555.666.777-88",
    "birth_date": "1980-01-10",
    "email": "bruno@example.com",
    "sex": "M",
    "crm": "CRM-RS 12345",
    "specialty": "Cardiologia"
  }
]
```

Sem token (ou com token inválido) a API responde `401`. Com `?limit=20&offset=0` a lista vem paginada (`count`, `next`, `previous`, `results`).

## Testes

```bash
python manage.py test tests
```

Os testes rodam em SQLite (deixe `TNS_NAME` vazio ou defina `USE_SQLITE=True`) e cobrem autenticação, CRUD, validações (CRM e e-mail), o fluxo completo de uma consulta (exame, receita e itens, com exclusão em cascata), busca, paginação e a proteção das telas web. O GitHub Actions roda lint e testes a cada push.

## Deploy

O arquivo [`render.yaml`](render.yaml) cria o serviço no [Render](https://render.com) (plano gratuito, com SQLite para demonstração): build com `build.sh` (dependências, `collectstatic`, `migrate` e usuário de demonstração) e Gunicorn como servidor. Para usar o Oracle em produção, preencha as variáveis do banco e envie a Wallet como *Secret File*.

## Decisões técnicas

- **Token em vez de sessão na API:** o app mobile não usa cookies; o token é enviado em cada requisição e pode ser revogado no admin.
- **Herança multi-tabela em `Person`:** paciente e médico compartilham CPF único e dados pessoais em uma tabela só, e cada um tem a sua tabela com os campos próprios.
- **Paginação opcional:** sem `?limit=` a lista vem inteira (o app usa assim); clientes que precisam de paginação pedem com `limit` e `offset`, sem quebrar o app.
- **Ordenação com desempate por `id`:** no Oracle, registros com a mesma data voltavam em ordem aleatória; ordenar por `-data, -id` deixa a lista estável.
- **SQLite como alternativa:** o Oracle exige Wallet e mTLS; com SQLite qualquer pessoa roda o projeto e os testes em segundos.

## Integrantes

- Lucas Veras Amui

## Licença

[MIT](LICENSE)
