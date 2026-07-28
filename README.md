# Task CRUD API

A simple CRUD API built with FastAPI for managing tasks.

## Features

- Create a task
- Read all tasks
- Read a task by ID
- Update a task
- Delete a task
- Swagger API documentation

## Technologies Used

- Python
- FastAPI
- Uvicorn
- Pydantic

## Installation

```bash
git clone <repository-url>
cd crud-api
python -m venv venv
```

### Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install fastapi uvicorn
```

Run the server:

```bash
uvicorn main:app --reload
```

Open Swagger:

```
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API information |
| GET | `/health` | Health check |
| GET | `/tasks` | Get all tasks |
| GET | `/tasks/{task_id}` | Get task by ID |
| POST | `/tasks` | Create task |
| PUT | `/tasks/{task_id}` | Update task |
| DELETE | `/tasks/{task_id}` | Delete task |

## Example Request

```bash
curl -X GET http://127.0.0.1:8000/tasks
```

## Swagger

Include the Swagger UI screenshot here after uploading it to the repository.

## Author

Areesha Fatima