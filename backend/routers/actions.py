from fastapi import APIRouter, HTTPException
from schemas import Task, RecentAction
from database import db
from datetime import datetime, timezone
import uuid

router = APIRouter(prefix="/api/actions", tags=["Actions"])

@router.post("/{action_id}/approve", response_model=Task)
async def approve_action(action_id: str):
    """
    Approve an extracted action, turning it into an official Task.
    """
    action = await db.get_action(action_id)
    if not action:
        raise HTTPException(status_code=404, detail="Action not found")
        
    if action.status != "pending_approval":
        raise HTTPException(status_code=400, detail="Action is not pending approval")

    # Mark action as approved
    await db.update_action(action_id, {"status": "approved"})

    # Create new task
    new_task = Task(
        id=str(uuid.uuid4()),
        title=action.title,
        owner=action.owner,
        due_date=action.due_date,
        priority=action.priority,
        status="todo",
        source_action_id=action.id,
        created_at=datetime.now(timezone.utc),
        updated_at=datetime.now(timezone.utc)
    )
    
    await db.save_task(new_task)

    # Log it
    await db.add_recent_action(RecentAction(
        id=str(uuid.uuid4()),
        description=f"Approved action: {action.title}",
        timestamp=datetime.now(timezone.utc),
        type="action_approved"
    ))

    return new_task

@router.post("/{action_id}/reject")
async def reject_action(action_id: str):
    """
    Reject an extracted action.
    """
    action = await db.get_action(action_id)
    if not action:
        raise HTTPException(status_code=404, detail="Action not found")
        
    await db.update_action(action_id, {"status": "rejected"})

    await db.add_recent_action(RecentAction(
        id=str(uuid.uuid4()),
        description=f"Rejected action: {action.title}",
        timestamp=datetime.now(timezone.utc),
        type="action_rejected"
    ))

    return {"status": "rejected", "action_id": action_id}
