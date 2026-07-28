from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Task(BaseModel):
    title: str
    done: bool = False

# In-memory storage
tasks = {
    1: {"id": 1, "title": "Learn FastAPI", "done": False},
    2: {"id": 2, "title": "Write Assignment", "done": False},
}

@app.get("/")
def home():
    return {"message": "Hello World"}

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    return tasks[task_id]

@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: Task):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")

    updated = {
        "id": task_id,
        "title": task.title,
        "done": task.done,
    }
    tasks[task_id] = updated
    return updated

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    deleted_task = tasks.pop(task_id)
    return deleted_task