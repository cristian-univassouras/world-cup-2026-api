# Copa do Mundo 2026 API

API REST para gerenciamento de seleções da Copa do Mundo 2026, construída com FastAPI, PostgreSQL e Docker.

## Tecnologias

- Python 3.12
- FastAPI
- SQLAlchemy 2.x + Alembic
- PostgreSQL 16
- Docker + Docker Compose
- Pytest

## Pré-requisitos

- Docker e Docker Compose instalados
- Python 3.12+ (apenas para rodar os testes localmente)

## Executar a Aplicação

1. Clone o repositório e entre no diretório:

```bash
cd trabalho
```

2. Suba os containers:

```bash
docker compose up --build -d
```

3. Acesse a API:

- Swagger UI: http://localhost:8000/docs
- Base URL: http://localhost:8000

4. Para parar:

```bash
docker compose down
```

## Endpoints

| Método | Rota | Descrição |
|---|---|---|
| POST | `/selecoes/` | Criar seleção |
| GET | `/selecoes/` | Listar todas |
| GET | `/selecoes/{id}` | Buscar por ID |
| PUT | `/selecoes/{id}` | Atualizar seleção |
| DELETE | `/selecoes/{id}` | Deletar seleção |

## Exemplo de Payload (POST/PUT)

```json
{
  "nome": "Brasil",
  "pais": "Brasil",
  "grupo": "A",
  "confederacao": "CONMEBOL",
  "treinador": "Dorival Junior",
  "fase_atual": "Grupos"
}
```

## Executar os Testes

Os testes usam SQLite em memória — não é necessário ter o Docker rodando.

1. Instale as dependências:

```bash
pip install -r requirements.txt
```

2. Execute os testes:

```bash
pytest tests/ -v
```

Esperado: 6 testes passando.
