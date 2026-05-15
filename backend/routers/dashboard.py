from fastapi import APIRouter
from typing import List
from schemas import DashboardMetrics, RecentAction
from database import db

router = APIRouter(prefix="/api", tags=["Dashboard"])

@router.get("/dashboard/metrics", response_model=DashboardMetrics)
async def get_metrics():
    """
    Get top-level metrics for the app shell dashboard.
    """
    return await db.get_metrics()

@router.get("/recent-actions", response_model=List[RecentAction])
async def get_recent_actions():
    """
    Get the feed of recent actions for the dashboard.
    """
    return await db.get_recent_actions()
