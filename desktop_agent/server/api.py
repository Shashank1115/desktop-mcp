# desktop_agent/server/api.py
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Dict, Optional
from . import orchestrator
from fastapi.staticfiles import StaticFiles # <-- Import this
from starlette.responses import FileResponse # <-- Import this

app = FastAPI()

# Mount the 'static' directory to serve files like index.html
app.mount("/static", StaticFiles(directory="static"), name="static")

class CommandRequest(BaseModel):
    command: str
    history: Optional[List[Dict[str, str]]] = None

@app.get("/")
async def read_index():
    """Serves the main HTML page."""
    return FileResponse('static/index.html')

@app.post("/api/execute-command")
def execute_command(request: CommandRequest):
    """Receives a command and conversation history."""
    result_dict = orchestrator.run_command(request.command, request.history)
    return result_dict