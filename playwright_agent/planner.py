# playwright_agent/planner.py
import json
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_web_plan(command: str):
    prompt = f"""
    You are a master web automation assistant. Your job is to convert a user's command into a JSON plan using Playwright's role locators.
    The plan requires a 'url' and a list of 'actions'. Valid actions are 'click', 'type', and 'scrape_text'.

    *** CRITICAL RULES ***
    1. To find elements, ALWAYS prefer role locators like getByRole or getByPlaceholder.
    2. To find a search bar, use getByPlaceholder('Search').
    3. To find a link or button, use getByRole('link', {{ name: 'Link Text' }}) or getByRole('button', {{ name: 'Button Text' }}).

    Examples:
    User command: "go to google.com and search for 'mangoes' and click the first result"
    Your response: {{
        "url": "https://www.google.com",
        "actions": [
            {{"action": "type", "selector_type": "placeholder", "selector_value": "Search", "text": "mangoes"}},
            {{"action": "press_key", "key": "Enter"}},
            {{"action": "click", "selector_type": "role", "selector_value": ["link", {{"name": "Mango - Wikipedia"}}]}}
        ]
    }}

    User command: "open youtube and search for 'blackrock'"
    Your response: {{
        "url": "https://www.youtube.com",
        "actions": [
            {{"action": "click", "selector_type": "role", "selector_value": ["button", {{"name": "Search"}}]}},
            {{"action": "type", "selector_type": "placeholder", "selector_value": "Search", "text": "blackrock"}},
            {{"action": "click", "selector_type": "role", "selector_value": ["button", {{"name": "Search"}}]}}
        ]
    }}

    User Command: "{command}"
    """
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"}
    )
    return json.loads(response.choices[0].message.content)