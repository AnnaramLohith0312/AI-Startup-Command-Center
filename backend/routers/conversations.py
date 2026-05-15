from fastapi import APIRouter, HTTPException
from typing import List
from schemas import ConversationInput, ExtractedAction, RecentAction
from services.extraction import extract_task_from_text
from database import db
from datetime import datetime, timezone

router = APIRouter(prefix="/api/conversations", tags=["Conversations"])

@router.post("/ingest", response_model=ExtractedAction)
async def ingest_conversation(input_data: ConversationInput):
    """
    Ingest a new conversation or note, run it through the LLM, and extract a pending action.
    """
    try:
        # Extract action
        action = await extract_task_from_text(input_data.text)
        
        # Save to DB
        await db.save_action(action)
        
        # Log recent action
        await db.add_recent_action(RecentAction(
            id=f"log_{action.id}",
            description=f"Ingested text from {input_data.source} and extracted an action.",
            timestamp=datetime.now(timezone.utc),
            type="ingestion"
        ))
        
        return action
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{conversation_id}/actions", response_model=List[ExtractedAction])
async def get_conversation_actions(conversation_id: str):
    """
    Placeholder: Retrieve actions linked to a specific conversation ID.
    (Currently returns all pending actions for demo purposes)
    """
    return [a for a in db.actions.values() if a.status == "pending_approval"]
