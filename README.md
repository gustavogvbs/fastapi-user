# FastAPI User

API REST de gerenciamento de usuários construída com **FastAPI**, **SQLAlchemy (async)** e **PostgreSQL**. O projeto segue uma arquitetura em camadas (controllers, views, composers, repositórios e validators), com injeção de dependências feita nos composers e testes unitários ao lado do código.

## ✨ Funcionalidades

- Cadastro de usuários
- Busca de usuários
- Remoção de usuários
- Validação dos dados de entrada (Pydantic e email-validator)
- Tratamento centralizado de erros HTTP (400, 404 e 422)
- Acesso assíncrono ao PostgreSQL com SQLAlchemy + asyncpg
- Documentação interativa automática (Swagger UI e ReDoc)

## 🛠️ Tecnologias

**Aplicação**

- [Python](https://www.python.org/)
- [FastAPI](https://fastapi.tiangolo.com/) 0.168
- [Uvicorn](https://www.uvicorn.org/) 0.56
- [SQLAlchemy](https://www.sqlalchemy.org/) 2.1 (modo assíncrono)
- [asyncpg](https://github.com/MagicStack/asyncpg) 0.32
- [Pydantic](https://docs.pydantic.dev/) 2.14 e pydantic-settings
- [email-validator](https://github.com/JoshData/python-email-validator)
- [python-dotenv](https://github.com/theskumar/python-dotenv)

**Infraestrutura**

- [Docker](https://www.docker.com/) e Docker Compose
- [PostgreSQL](https://www.postgresql.org/) 18

**Qualidade de código e testes**

- [pytest](https://docs.pytest.org/) e pytest-asyncio
- [Ruff](https://docs.astral.sh/ruff/), [Pylint](https://pylint.readthedocs.io/) e [isort](https://pycqa.github.io/isort/)
- [pre-commit](https://pre-commit.com/)

**Observabilidade**

- [Sentry SDK](https://docs.sentry.io/platforms/python/) e OpenTelemetry

## 🏗️ Arquitetura

A requisição percorre as camadas abaixo:

```
Rota → View → Controller → Repositório → Banco de dados
```

| Camada | Responsabilidade |
|--------|------------------|
| `main/routes` | Define as rotas da API |
| `main/composers` | Monta e injeta as dependências de cada caso de uso |
| `views` | Recebe a requisição HTTP e devolve a resposta |
| `controllers` | Regras de negócio de cada caso de uso |
| `validators` | Validação dos dados de entrada |
| `models/repositories` | Acesso ao banco de dados |
| `models/entities` | Entidades (tabelas) |
| `errors` | Tipos de erro HTTP e handler de erros |

## 📁 Estrutura do projeto

```
fastapi-user/
├── init/
│   └── schema.sql                # Schema de referência da estrutura do banco
├── src/
│   ├── controllers/              # Casos de uso (register, finder, deleter) + testes
│   │   └── interfaces/
│   ├── errors/                   # Handler e tipos de erro HTTP
│   │   └── error_types/
│   ├── main/
│   │   ├── composers/            # Injeção de dependências
│   │   ├── routes/               # Rotas (users_routes.py)
│   │   └── server/               # Configuração do servidor FastAPI
│   ├── models/
│   │   ├── entities/             # Entidade User
│   │   ├── repositories/         # Repositório de usuários + testes
│   │   └── settings/             # Conexão com o banco
│   ├── validators/               # Validação de criação de usuário
│   └── views/                    # Views e tipos de request/response HTTP
├── .exemple.env                  # Modelo das variáveis de ambiente
├── .pre-commit-config.yaml
├── .pylintrc
├── docker-compose.yml            # Banco PostgreSQL
├── pyproject.toml
├── requirements.txt
└── run.py                        # Ponto de entrada da aplicação
```

## 🚀 Como executar

### Pré-requisitos

- Python 3.`<versão>` ou superior
- [Docker](https://docs.docker.com/get-docker/) e Docker Compose

### 1. Clone o repositório

```bash
git clone https://github.com/gustavogvbs/fastapi-user.git
cd fastapi-user
```

### 2. Crie e ative o ambiente virtual

```bash
python -m venv venv
source venv/bin/activate      # Linux/macOS
venv\Scripts\activate         # Windows
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure as variáveis de ambiente

Copie o arquivo de exemplo e preencha os valores:

```bash
cp .exemple.env .env
```

```env
# Docker Environments - DATABASE
POSTGRES_USER=seu_usuario
POSTGRES_PASSWORD=sua_senha
POSTGRES_DB=nome_do_banco
POSTGRES_PORT=5432
```

### 5. Suba o banco de dados com Docker

```bash
docker compose up -d
```

Isso inicia um container PostgreSQL 18 na porta definida em `POSTGRES_PORT`, com os dados persistidos em um volume Docker.

### 6. Crie as tabelas (manual)

O arquivo `init/schema.sql` define a estrutura do banco e **não é executado automaticamente**. Rode-o manualmente com o banco já no ar:

**Linux / macOS / WSL / Git Bash**

```bash
docker compose exec -T postgres psql -U <POSTGRES_USER> -d <POSTGRES_DB> < init/schema.sql
```

**Windows (PowerShell)**

```powershell
Get-Content init/schema.sql | docker compose exec -T postgres psql -U <POSTGRES_USER> -d <POSTGRES_DB>
```

Substitua `<POSTGRES_USER>` e `<POSTGRES_DB>` pelos valores do seu `.env`.

Se preferir, execute o conteúdo do arquivo em qualquer cliente SQL (DBeaver, pgAdmin etc.) conectado ao banco.

Para parar o banco:

```bash
docker compose down
```

### 7. Inicie a API

```bash
python run.py
```

A API ficará disponível em `http://localhost:8000`.

## 📖 Documentação da API

Com o servidor rodando:

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 🔌 Endpoints

| Método | Rota | Descrição |
|--------|------|-----------|
| `<POST>` | `</users>` | Cadastra um novo usuário |
| `<GET>` | `</users/...>` | Busca usuário(s) |
| `<DELETE>` | `</users/{id}>` | Remove um usuário |

### Exemplo de requisição

```bash
curl -X POST http://localhost:8000/<rota> \
  -H "Content-Type: application/json" \
  -d '{"<campo>": "<valor>"}'
```

## 🧪 Testes

Os testes ficam junto do código (arquivos `*_test.py`):

```bash
pytest
```

## 🧹 Qualidade de código

O projeto usa pre-commit para rodar as verificações antes de cada commit:

```bash
pre-commit install
pre-commit run --all-files
```

Ferramentas individuais:

```bash
ruff check .
pylint src
isort .
```

## 📄 Licença

`<Defina a licença do projeto>`

## 👤 Autor

**Gustavo Vilas Bôas Silva**
GitHub: [@gustavogvbs](https://github.com/gustavogvbs)
