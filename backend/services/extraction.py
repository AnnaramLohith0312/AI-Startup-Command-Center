import json
import uuid
from datetime import datetime, timezone
import logging
from schemas import ExtractedAction
from utils.llm_client import llm_client

logger = logging.getLogger(__name__)

async def extract_task_from_text(text: str) -> ExtractedAction:
    """
    Takes raw text, passes it to the LLM, and parses the response into an ExtractedAction.
    """
    prompt = f"""
    You are an AI assistant helping to extract actionable tasks from unstructured conversations or notes.
    Analyze the following text and extract ONE primary action item if it exists.
    
    Return the result as a raw JSON object with the following schema:
    {{
        "title": "Short, actionable title",
        "owner": "Person responsible, or 'Unassigned'",
        "due_date": "YYYY-MM-DD or null",
        "priority": "low" | "medium" | "high" | "urgent",
        "rationale": "A 1-sentence explanation of why this was extracted"
    }}
    
    Text:
    "{text}"
    """
    
    try:
        # Call the configured LLM provider
        json_response = await llm_client.generate_json(prompt)
        
        # Parse and sanitize output
        data = json.loads(json_response)
        
        # Validate using Pydantic
        action = ExtractedAction(
            id=str(uuid.uuid4()),
            title=data.get("title", "Untitled Task"),
            owner=data.get("owner", "Unassigned"),
            due_date=data.get("due_date"),
            priority=data.get("priority", "medium"),
            rationale=data.get("rationale", "Extracted from text."),
            status="pending_approval",
            created_at=datetime.now(timezone.utc)
        )
        return action

    except json.JSONDecodeError as e:
        logger.error(f"Failed to parse JSON from LLM: {e}")
        # Fallback gracefully
        return ExtractedAction(
            id=str(uuid.uuid4()),
            title="Could not parse task",
            rationale="The AI failed to format the task properly.",
            created_at=datetime.now(timezone.utc)
        )
    except Exception as e:
        logger.error(f"Error during task extraction: {e}")
        raise e
