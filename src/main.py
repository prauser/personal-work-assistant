from fastapi import FastAPI
from src.core.config import get_settings

settings = get_settings()

app = FastAPI(
    title="Synapse - Personal Work Assistant",
    version="0.1.0",
    description="AI Agent integration for Slack, Jira, Confluence, and Outlook.",
    debug=settings.debug
)

@app.get("/health")
def health_check():
    return {"status": "ok", "env": settings.env}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "src.main:app", 
        host=settings.host, 
        port=settings.port, 
        reload=settings.debug
    )
