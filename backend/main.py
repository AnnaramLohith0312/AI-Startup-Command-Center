from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from config import settings
from routers import conversations, actions, dashboard, tasks

app = FastAPI(
    title="AI Startup OS Backend",
    description="Backend API for the AI Startup OS platform, handling conversation ingestion and task generation.",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API Routers
app.include_router(conversations.router)
app.include_router(actions.router)
app.include_router(dashboard.router)
app.include_router(tasks.router)

@app.get("/health", tags=["Health"])
async def health_check():
    """
    Basic health check endpoint.
    """
    return {"status": "ok", "message": "AI Startup OS Backend is running!"}
