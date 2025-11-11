# agent_tools/tool_manager.py
from .desktop import gui, window
from .filesystem import files
from .system import shell, os_control
from .writing import essay
from .vision import screen
from .office import powerpoint, excel
from .web import browser

TOOL_REGISTRY = {
    # GUI Tools
    "move_mouse": gui.move_mouse,
    "get_screen_resolution": gui.get_screen_resolution,
    "write_text": gui.write_text,
    "open_app_via_start_menu": gui.open_app_via_start_menu,
    "press_key": gui.press_key,
    "press_hotkey": gui.press_hotkey,

    # Window Management Tools
    "list_all_window_titles": window.list_all_window_titles,
    "get_active_window_title": window.get_active_window_title,
    "focus_window_by_title": window.focus_window_by_title,
    "close_window_by_title": window.close_window_by_title,

    # Filesystem Tools
    "list_directory": files.list_directory,
    "create_folder": files.create_folder,
    "read_file": files.read_file,
    "write_to_file": files.write_to_file,
    "change_directory": files.change_directory,
    "get_current_directory": files.get_current_directory,
    "summarize_pdf": files.summarize_pdf,
    "get_special_folder_path": files.get_special_folder_path,
    "unzip_file": files.unzip_file,
    
    # System Tools
    "run_shell_command": shell.run_shell_command,
    "sleep": shell.sleep,
    "set_wallpaper": os_control.set_wallpaper,
    "search_windows_settings": os_control.search_windows_settings,

    # Writing Tools
    "write_essay_in_notepad": essay.write_essay_in_notepad,
    "summarize_text": essay.summarize_text,

    # Vision Tools
    "analyze_screen": screen.analyze_screen,
    "find_and_click_text": screen.find_and_click_text,
    "click_in_center_of_text": screen.click_in_center_of_text,
    "click_element_near_text": screen.click_element_near_text,
    "wait_for_text_to_appear": screen.wait_for_text_to_appear,
    
    # Office Tools
    "create_presentation_live": powerpoint.create_presentation_live,
    "calculate_excel_column_total": excel.calculate_excel_column_total,

    # Web Tools
    "delegate_to_web_agent": browser.delegate_to_web_agent,
}

def execute_tool(name: str, kwargs: dict):
    """Finds and executes a tool from the registry."""
    if name not in TOOL_REGISTRY:
        return f"Error: Tool '{name}' not found."
    
    try:
        tool_function = TOOL_REGISTRY[name]
        return tool_function(**kwargs)
    except Exception as e:
        return f"Error executing tool '{name}' with arguments {kwargs}: {str(e)}"