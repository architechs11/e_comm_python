from fastapi import APIRouter
from app.schemas.task import Task

router = APIRouter()

tasks = []

@router.post("/tasks")
def create_task(task: Task):
    tasks.append(task)
    return {"message": "Task created", "task": task}

@router.get("/tasks")
def get_tasks():
    return tasks

@router.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            return task
    return {"error": "Task not found"}

@router.put("/tasks/{task_id}")
def edit_task(task_id: int, updated_title: str):
    for task in tasks:
        if task.id == task_id:
            task.title = updated_title
    return {"error": "Task could not be updated"}

@router.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            tasks.pop(task_id)
    return {"error": "Task could not be deleted"}