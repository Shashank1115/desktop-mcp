# playwright_agent/tool.py
from playwright.sync_api import sync_playwright, TimeoutError
import time

def perform_web_actions(url: str, actions: list):
    """
    Connects to the user's live Chrome instance and performs actions using role locators.
    """
    results = []
    with sync_playwright() as p:
        try:
            browser = p.chromium.connect_over_cdp("http://localhost:9222")
            context = browser.contexts[0]
            page = context.new_page()
            page.goto(url, timeout=30000)

            for i, action_step in enumerate(actions):
                action = action_step.get("action")
                selector_type = action_step.get("selector_type")
                selector_value = action_step.get("selector_value")
                
                element = None
                # --- NEW: Use the correct locator based on the plan ---
                if selector_type == "role":
                    element = page.get_by_role(selector_value[0], **selector_value[1])
                elif selector_type == "placeholder":
                    element = page.get_by_placeholder(selector_value)
                elif selector_type == "text":
                    element = page.get_by_text(selector_value)

                if action == "click":
                    element.first.click(timeout=10000)
                    results.append(f"Step {i+1}: Clicked '{selector_value}'.")
                
                elif action == "type":
                    text_to_type = action_step.get("text", "")
                    element.fill(text_to_type)
                    results.append(f"Step {i+1}: Typed into '{selector_value}'.")
                
                elif action == "press_key":
                    page.keyboard.press(action_step.get("key"))
                    results.append(f"Step {i+1}: Pressed key '{action_step.get('key')}'.")

            page.close()
            return "\n".join(results) if results else f"Successfully navigated to {url}."

        except Exception as e:
            return f"An error occurred in Playwright: {str(e)}. Make sure you launched Chrome with the special command."