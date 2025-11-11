import google.generativeai as genai
import config
from PIL import ImageGrab
import io
import pyautogui
import json
import time
import os

# Configure the Gemini client specifically for this vision tool
genai.configure(api_key=config.GOOGLE_API_KEY)

def analyze_screen(question: str):
    """
    Captures the screen, resizes it to be more efficient, sends it to a 
    vision model (Gemini 1.5 Flash), and returns an answer.
    """
    try:
        # 1. Capture the screen
        screenshot = ImageGrab.grab()
        
        # Resize the image to conserve tokens
        screenshot.thumbnail((1024, 1024))

        # 2. Save the resized image to an in-memory buffer
        img_byte_arr = io.BytesIO()
        screenshot.save(img_byte_arr, format='PNG')
        img_byte_arr = img_byte_arr.getvalue()

        # 3. Initialize the multimodal model
        # --- MODEL CHANGED TO 1.5 FLASH ---
        model = genai.GenerativeModel('gemini-1.5-flash-latest')

        # 4. Send the resized image and the question to the model
        response = model.generate_content([question, screenshot])
        
        return response.text
    except Exception as e:
        return f"Error analyzing screen: {str(e)}"
    
def find_and_click_text(text_to_find: str):
    """
    Analyzes the screen to find the coordinates of specific text and then clicks on it.
    """
    try:
        screenshot = ImageGrab.grab()
        # --- Use the faster and more generous Flash model ---
        model = genai.GenerativeModel('gemini-1.5-flash-latest')

        prompt = f"""
        Analyze the provided screenshot. Find the text "{text_to_find}".
        If you find the text, respond with ONLY a JSON object containing the bounding box of the text's location.
        The format should be: {{"x1": int, "y1": int, "x2": int, "y2": int}}.
        Do not add any other text or explanation. If you cannot find the text, respond with {{"error": "Text not found"}}.
        """
        
        response = model.generate_content([prompt, screenshot])
        
        response_text = response.text.strip().replace("```json", "").replace("```", "")
        coords = json.loads(response_text)

        if "error" in coords:
            return f"Error: Could not find the text '{text_to_find}' on the screen."

        x = (coords['x1'] + coords['x2']) / 2
        y = (coords['y1'] + coords['y2']) / 2
        
        pyautogui.click(x, y)
        
        return f"Successfully found and clicked on '{text_to_find}'."
    except Exception as e:
        return f"Error finding and clicking text: {str(e)}"
    
def click_element_near_text(anchor_text: str, x_offset: int, y_offset: int):
    """
    Finds an 'anchor' text on screen and clicks at a specified x, y offset from it.
    """
    try:
        screenshot = ImageGrab.grab()
        model = genai.GenerativeModel('gemini-1.5-flash-latest')
        prompt = f"""
        Analyze the screenshot. Find the text "{anchor_text}".
        Respond with ONLY a JSON object of its bounding box: {{"x1": int, "y1": int, "x2": int, "y2": int}}.
        If not found, respond with {{"error": "Text not found"}}.
        """
        response = model.generate_content([prompt, screenshot])
        response_text = response.text.strip().replace("```json", "").replace("```", "")
        coords = json.loads(response_text)

        if "error" in coords:
            return f"Error: Could not find the anchor text '{anchor_text}'."

        # Calculate the center of the anchor text
        anchor_x = (coords['x1'] + coords['x2']) / 2
        anchor_y = (coords['y1'] + coords['y2']) / 2
        
        # Calculate the final click coordinates
        click_x = anchor_x + x_offset
        click_y = anchor_y + y_offset
        
        pyautogui.click(click_x, click_y)
        
        return f"Successfully clicked at offset ({x_offset}, {y_offset}) from '{anchor_text}'."
    except Exception as e:
        return f"Error finding and clicking near text: {str(e)}"
    
def click_in_center_of_text(text_to_find: str):
    """
    Finds text on screen and clicks its dead center. More precise than find_and_click_text.
    """
    try:
        screenshot = ImageGrab.grab()
        model = genai.GenerativeModel('gemini-1.5-flash-latest')

        # A specific prompt asking the model for the center point
        prompt = f"""
        Analyze the provided screenshot. Find the text "{text_to_find}".
        If you find it, respond with ONLY a JSON object containing the absolute center coordinate of the text.
        The format should be: {{"x": int, "y": int}}.
        Do not add any other text. If you cannot find the text, respond with {{"error": "Text not found"}}.
        """
        
        response = model.generate_content([prompt, screenshot])
        
        response_text = response.text.strip().replace("```json", "").replace("```", "")
        coords = json.loads(response_text)

        if "error" in coords:
            return f"Error: Could not find the text '{text_to_find}' on the screen."

        pyautogui.click(coords['x'], coords['y'])
        
        return f"Successfully found and clicked in the center of '{text_to_find}'."
    except Exception as e:
        return f"Error finding and clicking center of text: {str(e)}"
    
def wait_for_text_to_appear(text_to_find: str, timeout: int = 10):
    """
    Waits for a specific text to appear on the screen, checking every second.
    Times out after a specified duration.
    """
    start_time = time.time()
    while time.time() - start_time < timeout:
        try:
            screenshot = ImageGrab.grab()
            model = genai.GenerativeModel('gemini-1.5-flash-latest')
            prompt = f"Does the exact text '{text_to_find}' appear anywhere in this image? Respond with ONLY the word 'yes' or 'no'."
            
            response = model.generate_content([prompt, screenshot])
            
            if 'yes' in response.text.lower():
                return f"Successfully found text '{text_to_find}' on the screen."
            
            time.sleep(1) # Wait 1 second before checking again
        except Exception as e:
            # Ignore transient errors and keep trying
            print(f"Waiting for text, encountered temporary error: {e}")
            time.sleep(1)
            
    return f"Error: Timed out after {timeout} seconds waiting for text '{text_to_find}'."

def find_and_click_image(image_path: str):
    """
    Finds a specific image (template) on the screen and clicks its center.
    """
    try:
        # Check if the image template exists
        if not os.path.exists(image_path):
            return f"Error: The image file '{image_path}' was not found in the library."
        
        # Find the center of the image on the screen
        location = pyautogui.locateCenterOnScreen(image_path, confidence=0.8)
        
        if location:
            pyautogui.click(location)
            return f"Successfully found and clicked the image at '{image_path}'."
        else:
            return f"Error: Could not find the image from '{image_path}' on the screen."
            
    except Exception as e:
        return f"Error finding and clicking image: {str(e)}"