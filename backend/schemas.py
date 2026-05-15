from pydantic import BaseModel, Field
from typing import List, Optional, Literal
from datetime import datetime

# ==========================================
# Input Schemas
# ==========================================
class ConversationInput(BaseModel):
    text: str = Field(..., description="The raw conversation, transcript, or pasted text.")
    source: str = Field("direct_input", description="Origin of the text (e.g., 'slack', 'email', 'direct_input')")

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    status: Optional[Literal["todo", "in_progress", "done", "cancelled"]] = None
    priority: Optional[Literal["low", "medium", "high", "urgent"]] = None
    owner: Optional[str] = None
    due_date: Optional[str] = None

# ==========================================
# Domain / Core Schemas
# ==========================================
class ExtractedAction(BaseModel):
    """Represents an action identified by the AI that needs human approval."""
    id: str
    title: str
    owner: Optional[str] = "Unassigned"
    due_date: Optional[str] = None
    priority: Literal["low", "medium", "high", "urgent"] = "medium"
    rationale: str = Field(..., description="Why the AI thinks this is a task based on the text.")
    status: Literal["pending_approval", "approved", "rejected"] = "pending_approval"
    created_at: datetime

class Task(BaseModel):
    """Represents an official approved task."""
    id: str
    title: str
    owner: Optional[str] = "Unassigned"
    due_date: Optional[str] = None
    priority: Literal["low", "medium", "high", "urgent"] = "medium"
    status: Literal["todo", "in_progress", "done", "cancelled"] = "todo"
    source_action_id: Optional[str] = None
    created_at: datetime
    updated_at: datetime

# ==========================================
# Output / Dashboard Schemas
# ==========================================
class RecentAction(BaseModel):
    id: str
    description: str
    timestamp: datetime
    type: Literal["task_created", "action_approved", "action_rejected", "ingestion"]

class DashboardMetrics(BaseModel):
    total_tasks: int
    pending_approvals: int
    tasks_completed_today: int
    active_conversations: int
