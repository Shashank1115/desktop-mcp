# desktop_agent/agent_tools/web/browser.py
import requests

def delegate_to_web_agent(command: str):
    """
    Sends a complex web-based command to the dedicated Playwright agent for execution.
    """
    try:
        # The Playwright server will be running on port 8001
        response = requests.post(
            "http://127.0.0.1:8001/execute-web-task",
            json={"command": command},
            timeout=180 # Long timeout for complex web tasks
        )
        response.raise_for_status()
        return response.json().get("result", "Web agent returned no result.")
    except requests.exceptions.RequestException as e:
        return f"Error communicating with the web agent: {str(e)}"