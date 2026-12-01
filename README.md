# VitaCare - Back-end

Sistema de gestão de clínica médica. Este repositório contém o back-end em **Django** (API REST para o aplicativo em React Native).

## Tecnologias

| Tecnologia | Uso |
|---|---|
| Python 3.12+ | Linguagem |
| Django 5.2 | Framework web e ORM |
| Django REST Framework 3.17 | API REST |
| django-cors-headers | Libera o acesso do aplicativo React Native |
| oracledb | Driver do banco Oracle |
| python-decouple | Lê as variáveis do arquivo `.env` |

## Funcionalidades

- Cadastro de pacientes com histórico médico
- Cadastro de médicos com CRM e especialidade
- Consultas com um ou mais diagnósticos (CID-10)
- Solicitação e acompanhamento de exames
- Receitas com vários medicamentos
- API REST completa para o front-end

## Apps do projeto

| App | O que faz |
|-----|-----------|
| `persons` | Model base de pessoa (herdado por paciente e médico) |
| `patients` | Pacientes |
| `doctors` | Médicos |
| `consults` | Consultas |
| `exams` | Exames |
| `prescriptions` | Receitas |
| `prescriptionitems` | Itens de cada receita |
| `cids` | Códigos CID-10 |
| `medications` | Medicamentos |
| `medicalhistories` | Histórico médico dos pacientes |

O diagrama de classes está em `Diagrama-de-Classe.png`.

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

# 5. gerar o token de acesso à API (usado pelo app)
python manage.py drf_create_token admin

# 6. subir o servidor
python manage.py runserver
```

A API fica em `http://localhost:8000/api/`. O painel admin fica em `/admin/`.

Para usar o app no celular (Expo Go), suba o servidor aberto para a rede local:

```bash
python manage.py runserver 0.0.0.0:8000
```

Com `DEBUG=True`, o `ALLOWED_HOSTS` aceita o IP do computador na rede.

### Variáveis do `.env`

| Variável | Exemplo |
|---|---|
| `SECRET_KEY` | chave secreta do Django |
| `DEBUG` | `True` |
| `DB_USER` | `ADMIN` |
| `DB_PASSWORD` | senha do usuário ADMIN do banco |
| `TNS_NAME` | nome terminado em `_high` no `tnsnames.ora` da Wallet |
| `TNS_ADMIN` | caminho da pasta da Wallet (opcional: vazio = pasta `Wallet_*` ao lado do `manage.py`) |
| `WALLET_PASSWORD` | senha definida ao baixar a Wallet |

O banco é um **Oracle Autonomous Database** acessado via **Wallet**. Coloque a pasta `Wallet_nomedobanco` descompactada na raiz do projeto (ela já está no `.gitignore`).

## API REST

Base: `http://localhost:8000/api/`

| Endpoint | Recurso |
|----------|---------|
| `/api/patients/` | Pacientes |
| `/api/doctors/` | Médicos |
| `/api/consults/` | Consultas |
| `/api/exams/` | Exames |
| `/api/prescriptions/` | Receitas |
| `/api/prescriptionitems/` | Itens de receita |
| `/api/cids/` | CIDs |
| `/api/medications/` | Medicamentos |
| `/api/medicalhistories/` | Históricos médicos |

Todos aceitam `GET`, `POST`, `PUT`, `PATCH` e `DELETE`.

### Autenticação por token

A API exige token. Cada requisição deve enviar o cabeçalho:

```
Authorization: Token SEU_TOKEN
```

O token é gerado com `python manage.py drf_create_token admin`, ou obtido via `POST /token-autenticacao/` com `username` e `password`. Sem token, a API responde `401`.

## Integrantes

- Lucas Veras Amui
- Vitor Mateus Alves de Souza
