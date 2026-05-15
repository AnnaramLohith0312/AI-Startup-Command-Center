import asyncio
from typing import Dict, List, Optional
from schemas import ExtractedAction, Task, RecentAction, DashboardMetrics

# In-memory store simulating a database
class Database:
    def __init__(self):
        self.actions: Dict[str, ExtractedAction] = {}
        self.tasks: Dict[str, Task] = {}
        self.recent_actions: List[RecentAction] = []
        self._lock = asyncio.Lock()

    async def save_action(self, action: ExtractedAction):
        async with self._lock:
            self.actions[action.id] = action

    async def get_action(self, action_id: str) -> Optional[ExtractedAction]:
        return self.actions.get(action_id)

    async def update_action(self, action_id: str, updates: dict) -> Optional[ExtractedAction]:
        async with self._lock:
            if action_id in self.actions:
                action = self.actions[action_id]
                updated_data = action.model_dump()
                updated_data.update(updates)
                updated_action = ExtractedAction(**updated_data)
                self.actions[action_id] = updated_action
                return updated_action
            return None

    async def save_task(self, task: Task):
        async with self._lock:
            self.tasks[task.id] = task

    async def get_task(self, task_id: str) -> Optional[Task]:
        return self.tasks.get(task_id)

    async def get_all_tasks(self) -> List[Task]:
        return list(self.tasks.values())

    async def update_task(self, task_id: str, updates: dict) -> Optional[Task]:
        async with self._lock:
            if task_id in self.tasks:
                task = self.tasks[task_id]
                updated_data = task.model_dump()
                updated_data.update(updates)
                updated_task = Task(**updated_data)
                self.tasks[task_id] = updated_task
                return updated_task
            return None

    async def add_recent_action(self, action: RecentAction):
        async with self._lock:
            self.recent_actions.insert(0, action)
            # Keep only the latest 50 actions
            self.recent_actions = self.recent_actions[:50]

    async def get_recent_actions(self) -> List[RecentAction]:
        return self.recent_actions

    async def get_metrics(self) -> DashboardMetrics:
        # Calculate metrics from in-memory stores
        total_tasks = len(self.tasks)
        pending_approvals = sum(1 for a in self.actions.values() if a.status == "pending_approval")
        # For simplicity, assuming all "done" tasks were completed today
        tasks_completed_today = sum(1 for t in self.tasks.values() if t.status == "done")
        
        return DashboardMetrics(
            total_tasks=total_tasks,
            pending_approvals=pending_approvals,
            tasks_completed_today=tasks_completed_today,
            active_conversations=0 # Mocked for now
        )

# Global singleton database instance
db = Database()
