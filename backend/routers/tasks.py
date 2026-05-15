from fastapi import APIRouter, HTTPException
from typing import List
from schemas import Task, TaskUpdate
from database import db
from datetime import datetime, timezone

router = APIRouter(prefix="/api/tasks", tags=["Tasks"])

@router.get("", response_model=List[Task])
async def list_tasks():
    """
    List all official tasks.
    """
    return await db.get_all_tasks()

@router.patch("/{task_id}", response_model=Task)
async def update_task(task_id: str, updates: TaskUpdate):
    """
    Update a task (e.g. change status, owner, etc.)
    """
    task = await db.get_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    # Only include fields that were explicitly set
    update_data = updates.model_dump(exclude_unset=True)
    update_data["updated_at"] = datetime.now(timezone.utc)

    updated_task = await db.update_task(task_id, update_data)
    return updated_task
