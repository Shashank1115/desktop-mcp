# playwright_agent/main.py
import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel
import planner
import tool

app = FastAPI()

class WebTaskRequest(BaseModel):
    command: str

@app.post("/execute-web-task")
def execute_web_task(request: WebTaskRequest):
    try:
        # 1. Generate the detailed web plan
        plan = planner.generate_web_plan(request.command)
        url = plan.get("url")
        actions = plan.get("actions")
        
        # 2. Execute the web plan
        result = tool.perform_web_actions(url, actions)
        
        return {"result": result}
    except Exception as e:
        return {"result": f"An error occurred in the web agent: {str(e)}"}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8001)