from fastapi import APIRouter, HTTPException
from pathlib import Path
from app.psychopy_wrapper import wrapper
from app.core.config import settings

router = APIRouter()

@router.post("/local")
def run_local_experiment():
    """
    Prepare the current experiment for local running.
    Returns the URL to the generated index.html.
    """
    try:
        # Define output directory for static files
        # We use a fixed directory 'experiment' inside 'static' for now
        # In a multi-user env, this should be unique per user/session
        base_dir = Path(__file__).resolve().parent.parent.parent.parent
        static_dir = base_dir / "static"
        output_dir = static_dir / "experiment"
        
        wrapper.prepare_local_run(output_dir)
        
        # Construct the URL
        # Assuming the frontend can access the backend via the configured API URL
        # If running in Docker, we might need to be careful about localhost vs container hostname
        # For local dev, localhost is fine.
        
        # We return a relative path or full URL depending on how frontend consumes it
        # Let's return a relative path for now, frontend can prepend API base URL
        return {"url": "/api/static/experiment/index.html"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
