import json
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

DATA_FILE = Path("/workspace/task-board/data/tasks.json")
DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

app = FastAPI(title="Task Board API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

Status = Literal["todo", "in-progress", "done"]


class Task(BaseModel):
    id: str
    title: str
    description: str = ""
    status: Status = "todo"
    created_at: str


class CreateTask(BaseModel):
    title: str
    description: str = ""


class UpdateTask(BaseModel):
    title: str | None = None
    description: str | None = None
    status: Status | None = None


def load() -> list[dict]:
    if not DATA_FILE.exists():
        return []
    return json.loads(DATA_FILE.read_text())


def save(tasks: list[dict]) -> None:
    DATA_FILE.write_text(json.dumps(tasks, indent=2))


@app.get("/tasks", response_model=list[Task])
def list_tasks():
    return load()


@app.post("/tasks", response_model=Task, status_code=201)
def create_task(body: CreateTask):
    tasks = load()
    task = {
        "id": str(uuid.uuid4())[:8],
        "title": body.title,
        "description": body.description,
        "status": "todo",
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    tasks.append(task)
    save(tasks)
    return task


@app.patch("/tasks/{task_id}", response_model=Task)
def update_task(task_id: str, body: UpdateTask):
    tasks = load()
    for task in tasks:
        if task["id"] == task_id:
            if body.title is not None:
                task["title"] = body.title
            if body.description is not None:
                task["description"] = body.description
            if body.status is not None:
                task["status"] = body.status
            save(tasks)
            return task
    raise HTTPException(status_code=404, detail="Task not found")


@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: str):
    tasks = load()
    remaining = [t for t in tasks if t["id"] != task_id]
    if len(remaining) == len(tasks):
        raise HTTPException(status_code=404, detail="Task not found")
    save(remaining)
