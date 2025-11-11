# File: playwright_agent/tool.py
# This is the new DEBUGGING version.

from playwright.sync_api import sync_playwright, TimeoutError

def perform_web_actions(url: str, actions: list):
    """
    Connects to the user's live Chrome instance (launched with debugging port) 
    and performs actions in a new tab.
    """
    print("\n--- DEBUG: Inside perform_web_actions function ---")
    results = []
    with sync_playwright() as p:
        print("--- DEBUG: Playwright context manager started. ---")
        try:
            print(f"--- DEBUG: Attempting to connect to Chrome on http://localhost:9222...")
            # Set a timeout for the connection attempt
            browser = p.chromium.connect_over_cdp("http://localhost:9222", timeout=10000)
            print("✅ --- DEBUG: SUCCESSFULLY CONNECTED to browser via CDP! --- ✅")
            
            context = browser.contexts[0]
            print(f"--- DEBUG: Found {len(browser.contexts)} browser contexts. Using the first one. ---")

            page = context.new_page()
            print("--- DEBUG: Opened a new tab in your existing Chrome window. ---")

            print(f"--- DEBUG: Navigating to {url}... ---")
            page.goto(url, timeout=60000)
            print(f"--- DEBUG: Navigation to {url} complete. ---")

            selector = "N/A" # Initialize selector for error logging
            # Loop through and execute the actions provided
            for i, action_step in enumerate(actions):
                action = action_step.get("action")
                selector = action_step.get("selector")
                
                print(f"--- DEBUG: Executing step {i+1}: {action} on '{selector}' ---")

                if action == "click":
                    page.locator(selector).first.click(timeout=15000)
                    results.append(f"Step {i+1}: Clicked '{selector}'.")
                
                elif action == "type":
                    text_to_type = action_step.get("text", "")
                    page.locator(selector).fill(text_to_type, timeout=15000)
                    results.append(f"Step {i+1}: Typed '{text_to_type}' into '{selector}'.")
                
                page.wait_for_timeout(500)

            print("\n✅ --- DEBUG: All actions completed successfully. --- ✅")
            return "\n".join(results) if results else f"Successfully navigated to {url}."

        except Exception as e:
            # This block will run if any part of the 'try' block fails
            print("\n" + "#" * 50)
            print("❌ --- DEBUG: AN EXCEPTION OCCURRED! --- ❌")
            print(f"--- DEBUG: Python Exception Type: {type(e).__name__} ---")
            print(f"--- DEBUG: Exception Details: {str(e)} ---")
            print("#" * 50 + "\n")
            
            return f"An error occurred: {str(e)}. Please check the terminal for DEBUG messages. Did you launch Chrome with '--remote-debugging-port=9222' and close all other instances first?"

# --- test.py ---
# File: test.py
# Use this exact test script.

from playwright_agent.tool import perform_web_actions

# --- Define the test actions ---
target_url = "https://www.wikipedia.org/"

actions_to_perform = [
    {
        "action": "type",
        "selector": "#searchInput",
        "text": "Playwright web automation"
    },
    {
        "action": "click",
        "selector": "button[type='submit']"
    }
]

# --- Run the test ---
print("🚀 Starting the Playwright test...")
result = perform_web_actions(url=target_url, actions=actions_to_perform)

print("\n--- Final Test Results ---")
print(result)
print("--------------------------")
