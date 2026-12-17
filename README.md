# Todo List API

API REST para gerenciamento de tarefas e categorias, desenvolvida com Django e Django REST Framework.

## Tecnologias

- Python 3.15+
- Django 6.1+
- Django REST Framework
- SQLite

## Executando o projeto

### 1. Clonar o repositorio

```bash
git clone https://github.com/guihsil/todo-list.git
cd todo-list
```

### 2. Criar e ativar um ambiente virtual

```bash
python -m venv .venv
source .venv/bin/activate
```

No Windows, use:

```powershell
.venv\Scripts\activate
```

### 3. Instalar as dependencias

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Como alternativa, o projeto também possui `pyproject.toml` e pode ser executado com Poetry:

```bash
poetry install
```

### 4. Preparar o banco de dados

```bash
python manage.py migrate
```

### 5. Iniciar o servidor

```bash
python manage.py runserver
```

A API estará disponível em `http://127.0.0.1:8000/api/`.

Você também pode abrir o painel administrativo em `http://127.0.0.1:8000/admin/`.

## Base URL

```text
http://127.0.0.1:8000/api
```

## Endpoints de tarefas

| Metodo | Rota | Descricao |
|---|---|---|
| `GET` | `/tasks/` | Lista todas as tarefas |
| `GET` | `/task/<id>` | Busca uma tarefa pelo ID |
| `POST` | `/create_task/` | Cria uma tarefa |
| `PUT` | `/update_task/<id>` | Atualiza uma tarefa |
| `DELETE` | `/delete_task/<id>` | Remove uma tarefa |

### Parametros de filtro em `GET /tasks/`

| Parametro | Valores | Exemplo |
|---|---|---|
| `status` | `PENDING`, `IN_PROGRESS`, `COMPLETED`, `CANCELED` | `/tasks/?status=PENDING` |
| `priority` | `LOW`, `MEDIUM`, `HIGH`, `URGENT` | `/tasks/?priority=HIGH` |
| `category_id` | UUID da categoria | `/tasks/?category_id=<UUID>` |
| `overdue` | `true` | `/tasks/?overdue=true` |
| `search` | Texto pesquisado no titulo | `/tasks/?search=estudar` |
| `limit` | Quantidade de itens por pagina | `/tasks/?limit=10` |
| `page` | Numero da pagina | `/tasks/?page=2` |

Os filtros podem ser combinados:

```text
GET /api/tasks/?status=PENDING&priority=HIGH&overdue=true&page=1&limit=10
```

### Criar tarefa

```http
POST /api/create_task/
Content-Type: application/json
```

```json
{
  "title": "Estudar Django",
  "description": "Revisar serializers e viewsets",
  "status": "PENDING",
  "priority": "HIGH",
  "due_date": "2026-12-20T18:00:00Z",
  "category_id": "<UUID_DA_CATEGORIA>"
}
```

Campos obrigatorios:

- `title`: texto com ate 150 caracteres
- `description`: texto com ate 1000 caracteres
- `due_date`: data e hora em formato ISO 8601
- `category_id`: UUID de uma categoria existente

Os campos opcionais sao `status` e `priority`. Seus valores padrao sao `PENDING` e `MEDIUM`, respectivamente.

### Atualizar tarefa

```http
PUT /api/update_task/<id>
Content-Type: application/json
```

```json
{
  "id": "<UUID_DA_TAREFA>",
  "title": "Estudar Django REST",
  "description": "Estudar autenticacao e filtros",
  "status": "IN_PROGRESS",
  "priority": "URGENT",
  "due_date": "2026-12-21T18:00:00Z",
  "category_id": "<UUID_DA_CATEGORIA>"
}
```

### Remover tarefa

```http
DELETE /api/delete_task/<id>
```

## Endpoints de categorias

| Metodo | Rota | Descricao |
|---|---|---|
| `GET` | `/categories/` | Lista todas as categorias |
| `GET` | `/category/<id>` | Busca uma categoria pelo ID |
| `POST` | `/create_category/` | Cria uma categoria |
| `PUT` | `/update_category/<id>` | Atualiza uma categoria |
| `DELETE` | `/delete_category/<id>` | Remove uma categoria |

### Criar categoria

```http
POST /api/create_category/
Content-Type: application/json
```

```json
{
  "name": "Estudos"
}
```

`name` possui limite de 100 caracteres.

### Atualizar categoria

```http
PUT /api/update_category/<id>
Content-Type: application/json
```

```json
{
  "id": "<UUID_DA_CATEGORIA>",
  "name": "Trabalho"
}
```

### Remover categoria

```http
DELETE /api/delete_category/<id>
```

## Exemplos com cURL

Criar uma categoria:

```bash
curl -X POST http://127.0.0.1:8000/api/create_category/ \
  -H "Content-Type: application/json" \
  -d '{"name":"Estudos"}'
```

Listar tarefas pendentes:

```bash
curl "http://127.0.0.1:8000/api/tasks/?status=PENDING"
```

Criar uma tarefa:

```bash
curl -X POST http://127.0.0.1:8000/api/create_task/ \
  -H "Content-Type: application/json" \
  -d '{
    "title":"Estudar Django",
    "description":"Revisar serializers",
    "status":"PENDING",
    "priority":"HIGH",
    "due_date":"2026-12-20T18:00:00Z",
    "category_id":"<UUID_DA_CATEGORIA>"
  }'
```

Remover uma tarefa:

```bash
curl -X DELETE "http://127.0.0.1:8000/api/delete_task/<UUID_DA_TAREFA>"
```

## Formato das respostas

As respostas de erro podem usar os seguintes status HTTP:

| Status | Situacao |
|---|---|
| `200 OK` | Consulta realizada |
| `201 Created` | Recurso criado |
| `202 Accepted` | Recurso atualizado ou removido |
| `400 Bad Request` | Dados invalidos ou requisicao malformada |
| `404 Not Found` | Recurso nao encontrado |

As listagens paginadas da API possuem o formato:

```json
{
  "count": 10,
  "next": "http://127.0.0.1:8000/api/tasks/?page=2",
  "previous": null,
  "results": []
}
```
