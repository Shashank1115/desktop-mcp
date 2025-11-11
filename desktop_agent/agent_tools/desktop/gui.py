# agent_tools/desktop/gui.py
import pyautogui
import time
from typing import List

def move_mouse(x: int, y: int):
    """Moves the mouse to the specified screen coordinates."""
    try:
        pyautogui.moveTo(x, y, duration=0.25)
        return f"Successfully moved mouse to ({x}, {y})."
    except Exception as e:
        return f"Error moving mouse: {str(e)}"

def get_screen_resolution():
    """Returns the screen resolution."""
    try:
        width, height = pyautogui.size()
        return f"Screen resolution is {width}x{height}."
    except Exception as e:
        return f"Error getting screen resolution: {str(e)}"
    
def write_text(text: str):
    """Types the given text at the current cursor position."""
    time.sleep(2)
    try:
        pyautogui.write(text, interval=0.02)
        return f"Successfully typed: '{text}'"
    except Exception as e:
        return f"Error typing text: {str(e)}"
    
def open_app_via_start_menu(app_name: str):
    """
    Opens an application by pressing the Windows key, typing the name, and pressing Enter.
    """
    try:
        # Press the Windows key to open the start menu
        pyautogui.press('win')
        time.sleep(1) # Wait for the start menu to open

        # Type the application name
        pyautogui.write(app_name, interval=0.1)
        time.sleep(1) # Wait for search results to appear

        # Press Enter to launch the top result
        pyautogui.press('enter')
        
        return f"Successfully attempted to launch '{app_name}' via the Start Menu."
    except Exception as e:
        return f"Error launching application: {str(e)}"
def press_key(key: str):
    """Presses a single keyboard key (e.g., 'enter', 'esc', 'tab')."""
    try:
        pyautogui.press(key)
        return f"Successfully pressed the '{key}' key."
    except Exception as e:
        return f"Error pressing key '{key}': {str(e)}"
def press_hotkey(keys: List[str]):
    """Presses a combination of keys simultaneously (e.g., ['ctrl', 'f'])."""
    try:
        pyautogui.hotkey(*keys)
        return f"Successfully pressed the hotkey: {', '.join(keys)}"
    except Exception as e:
        return f"Error pressing hotkey: {str(e)}"
    
