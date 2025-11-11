# agent_tools/system/os_control.py
import ctypes
import os
import subprocess
import time
import pyautogui

def set_wallpaper(image_path: str):
    """
    Sets the desktop wallpaper to the specified image file.
    The path must be an absolute path.
    """
    try:
        # Check if the file exists
        if not os.path.exists(image_path):
            return f"Error: The image file was not found at '{image_path}'."

        # Use the Windows SystemParametersInfo function to set the wallpaper
        SPI_SETDESKWALLPAPER = 20
        ctypes.windll.user32.SystemParametersInfoW(SPI_SETDESKWALLPAPER, 0, image_path, 3)
        return f"Successfully set wallpaper to '{image_path}'."
    except Exception as e:
        return f"Error setting wallpaper: {str(e)}"
def search_windows_settings(query: str):
    """Opens Windows Settings and searches for a specific query."""
    try:
        # Open the settings app using its special command
        subprocess.Popen("start ms-settings:", shell=True)
        time.sleep(2) # Wait for settings to open
        
        # The cursor should automatically be in the search bar
        pyautogui.write(query, interval=0.05)
        pyautogui.press('enter')
        return f"Successfully searched for '{query}' in Windows Settings."
    except Exception as e:
        return f"Error searching windows settings: {str(e)}"   