# agent/planner.py
import json
from groq import Groq
import config
from typing import List, Dict, Optional

client = Groq(api_key=config.GROQ_API_KEY)

def generate_plan(command: str, history: Optional[List[Dict[str, str]]] = None):
    """
    Generates a tool execution plan using Groq, with conversation history for context.
    """
    if history is None:
        history = []
        
    # --- FINAL CONSOLIDATED PROMPT ---
    prompt = """
     You are a meticulous AI assistant that converts user commands into a precise JSON plan to control a computer.
    Your response MUST be a valid JSON object or a list of JSON objects.

    *** CRITICAL RULES ***
    1.If the user's command involves Browse the web, using a browser, or going to a URL, you MUST use the 'delegate_to_web_agent' tool.
    2. Pass the user's entire, original command into the 'command' parameter.
    3. For all non-web tasks, use the other available tools.
    4. To use the output from a previous step, use the exact placeholder "output_of_step_N".
    5. EVERY tool call MUST have two keys: "tool_name" and "parameters". If no arguments, "parameters" must be {{}}.
    6. ABSOLUTELY NO calculations, comments, or Python code like '+' are allowed inside the JSON values. It must be pure JSON.
    7. For conversational replies, questions, or explanations where no desktop tool is needed, you MUST use the 'direct_answer' tool.

    
    Here are the available tools:
    # ... (list of all your tools) ...
    - open_app_via_start_menu(app_name: str): Opens an application.
    - press_key(key: str): Presses a single key like 'enter' or 'tab'.
    - write_text(text: str): Types text.
    - list_directory(path: str = '.'): Lists files and folders.
    - read_file(path: str): Reads the content of a text file.
    - open_app_via_start_menu(app_name: str): Opens an application like 'Notepad'.
    - direct_answer(answer_text: str): Responds directly to the user.
    - unzip_file(zip_path: str, extract_to: str): Unzips a .zip file to a destination folder.
    Here is the complete list of available tools:
    # GUI Tools
    - move_mouse(x: int, y: int): Moves the mouse.
    - get_screen_resolution(): Gets screen resolution.
    - write_text(text: str): Types the given text.
    - open_app_via_start_menu(app_name: str): Opens an application like 'Notepad' or 'Zoom' using the Start Menu. This is the preferred way to open apps.
    - press_key(key: str): Presses a single key like 'enter' or 'esc'.
    - press_hotkey(keys: list): Presses a key combination, e.g., ['ctrl', 'f'].

    # Window Management Tools
    - list_all_window_titles(): Lists all open window titles.
    - get_active_window_title(): Gets the currently active window's title.
    - focus_window_by_title(title: str): Focuses on a window by its title.
    - close_window_by_title(title: str): Closes a window by its title.

    # Filesystem Tools
    - list_directory(path: str = '.'): Lists files and folders.
    - create_folder(path: str): Creates a new folder.
    - read_file(path: str): Reads the content of a text file.
    - write_to_file(path: str, content: str): Writes content directly to a file.
    - change_directory(path: str): Changes the current directory.
    - get_current_directory(): Gets the current directory.
    - get_special_folder_path(folder_name: str): Finds the path to 'Desktop', 'Documents', or 'Screenshots'.
    - summarize_pdf(path: str, summary_length: str = "a few bullet points"): Reads and summarizes a PDF.

    # System Tools
    - run_shell_command(command: str): Executes a shell command.
    - sleep(seconds: float): Pauses execution.
    - set_wallpaper(image_path: str): Sets the desktop wallpaper to an image at a specific path.
    - search_windows_settings(query: str): Opens and searches in the main Windows Settings app.



    # Writing Tools
    - write_essay_in_notepad(topic: str): Generates an essay and pastes it into Notepad.
    - summarize_text(text_to_summarize: str): Generates a summary of a given text.

    # Vision Tools
    - analyze_screen(question: str): Answers a question about what is currently on the screen.
    - find_and_click_text(text_to_find: str): Visually finds text on the screen and clicks on its location. Use this to click buttons or select items.
    - click_element_near_text(anchor_text: str, x_offset: int, y_offset: int): Finds an anchor text and clicks at an offset.

    # Conversational Tools
    - direct_answer(answer_text: str): Responds directly to the user.
    
    # Office Tools
    - create_presentation_live(topic: str, path: str): Generates content and builds a .pptx file live on screen.
    - calculate_excel_column_total(path: str, column_name: str, sheet_name: str = 0): Reads an Excel file and calculates the sum of a column.
    
    # web Tools
    - delegate_to_web_agent(command: str): For ALL web-related tasks. This tool will handle all web interactions, including logging in, clicking links, and scraping content.

    Examples:
    User command: "open whatsapp, message 'Aryan' and say 'hello there'"
    Your response: [
        {{"tool_name": "open_app_via_start_menu", "parameters": {{"app_name": "WhatsApp"}}}},
        {{"tool_name": "sleep", "parameters": {{"seconds": 5}}}},
        {{"tool_name": "press_hotkey", "parameters": {{"keys": ["ctrl", "f"]}}}},
        {{"tool_name": "sleep", "parameters": {{"seconds": 1}}}},
        {{"tool_name": "write_text", "parameters": {{"text": "Aryan"}}}},
        {{"tool_name": "sleep", "parameters": {{"seconds": 3}}}},
        {{"tool_name": "press_key", "parameters": {{"key": "enter"}}}},
        {{"tool_name": "sleep", "parameters": {{"seconds": 2}}}},
        {{"tool_name": "find_and_click_text", "parameters": {{"text_to_find": "Type a message"}}}},
        {{"tool_name": "write_text", "parameters": {{"text": "hello there"}}}},
        {{"tool_name": "press_key", "parameters": {{"key": "enter"}}}}
    ]
    
    User command: "create a presentation about space and save it on my desktop as space.pptx"
    Your response: [
        {{"tool_name": "get_special_folder_path", "parameters": {{"folder_name": "Desktop"}}}},
        {{"tool_name": "create_presentation_live", "parameters": {{"topic": "space", "path": "output_of_step_1\\\\space.pptx"}}}}
    ]

    User command: "read the main.py file and summarize it"
    Your response: [
        {{"tool_name": "read_file", "parameters": {{"path": "main.py"}}}},
        {{"tool_name": "summarize_text", "parameters": {{"text_to_summarize": "output_of_step_1"}}}},
        {{"tool_name": "direct_answer", "parameters": {{"answer_text": "output_of_step_2"}}}}
    ]
    
    User command: "what is the text on the google.com homepage?"
    Your response: [{{"tool_name": "get_webpage_content", "parameters": {{"url": "https://google.com"}}}}]

    User command: "set my wallpaper to the 'space.jpg' image on my desktop"
    Your response: [
        {{"tool_name": "get_special_folder_path", "parameters": {{"folder_name": "Desktop"}}}},
        {{"tool_name": "set_wallpaper", "parameters": {{"image_path": "output_of_step_1\\\\space.jpg"}}}}
    ]

 User command: "connect to my bluetooth headset 'Boat Rockerz 510'"
    Your response: [
        {{"tool_name": "search_windows_settings", "parameters": {{"query": "Bluetooth"}}}},
        {{"tool_name": "sleep", "parameters": {{"seconds": 3}}}},
        {{"tool_name": "find_and_click_text", "parameters": {{"text_to_find": "Connect"}}}}
    ]

 User command: "open notepad, wait for it to be ready, then type 'Success'"
    Your response: [
        {{"tool_name": "open_app_via_start_menu", "parameters": {{"app_name": "Notepad"}}}},
        {{"tool_name": "wait_for_text_to_appear", "parameters": {{"text_to_find": "Untitled - Notepad"}}}},
        {{"tool_name": "focus_window_by_title", "parameters": {{"title": "Untitled - Notepad"}}}},
        {{"tool_name": "write_text", "parameters": {{"text": "Success"}}}},
        {{"tool_name": "analyze_screen", "parameters": {{"question": "Does the notepad window contain the word 'Success'?"}}}}
    ]
    
 User command: "go to leetcode.com and click on the problems link"
    Your response: [{{"tool_name": "delegate_to_web_agent", "parameters": {{"command": "go to leetcode.com and click on the problems link"}}}}]

    
 User command: "lock the computer"
    Your response: {{"tool_name": "press_key", "parameters": {{"key": "F10"}}}}

 User command: "on my phone, find the app 'WhatsApp' and open it"
    Your response: [
        {{"tool_name": "focus_window_by_title", "parameters": {{"title": "SM-S711B"}}}},
        {{"tool_name": "write_text", "parameters": {{"text": "WhatsApp"}}}},
        {{"tool_name": "sleep", "parameters": {{"seconds": 2}}}},
        {{"tool_name": "press_key", "parameters": {{"key": "enter"}}}}
    ]

    User Command: "{command}"
    """.format(command=command)
    
     
    messages = [
        {"role": "system", "content": prompt}
    ] + history[1:] + [ # Start history from the first real exchange
        {"role": "user", "content": command}
    ]

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            temperature=0.0
        )
        plan_json = response.choices[0].message.content.strip()

        if not plan_json:
            return {"error": "The AI planner returned an empty response."}

        start_brace = plan_json.find('{')
        start_bracket = plan_json.find('[')
        
        if start_brace == -1 and start_bracket == -1:
            return {"error": f"No JSON found in AI response: {plan_json}"}
        
        if start_brace == -1: start_index = start_bracket
        elif start_bracket == -1: start_index = start_brace
        else: start_index = min(start_brace, start_bracket)
            
        json_string_to_parse = plan_json[start_index:]
        
        decoded_plan, _ = json.JSONDecoder().raw_decode(json_string_to_parse)
        return decoded_plan
        
    except json.JSONDecodeError as e:
        return {"error": f"Failed to decode JSON from AI. Error: {e}. Response was: {plan_json}"}
    except Exception as e:
        return {"error": f"An unexpected error occurred: {str(e)}"}