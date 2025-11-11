# agent_tools/writing/essay.py
from groq import Groq  # <-- Import Groq
import config
import pyautogui
import time
import subprocess
import pyperclip

# Initialize the Groq client just for this tool
client = Groq(api_key=config.GROQ_API_KEY)

def _generate_essay_text(topic: str):
    """A helper function to generate essay content using Groq."""
    try:
        # Use a simple prompt for content generation
        response = client.chat.completions.create(
            model="llama3-8b-8192",  # Using the faster 8B model for content is fine
            messages=[
                {"role": "system", "content": "You are a helpful writing assistant."},
                {"role": "user", "content": f"Write a short, three-paragraph essay on the following topic: {topic}"}
            ],
            temperature=0.7, # A little creativity is good for essays
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Error generating essay with Groq: {e}")
        return "Sorry, I was unable to generate the essay text."

def write_essay_in_notepad(topic: str):
    """
    Generates an essay on a topic, opens Notepad, and pastes it directly.
    """
    try:
        # Step 1: Generate the essay content
        print(f"Generating essay on: {topic}...")
        essay_text = _generate_essay_text(topic)
        if "unable to generate" in essay_text:
            return essay_text

        # Step 2: Copy the essay to the clipboard
        print("Copying essay to clipboard...")
        pyperclip.copy(essay_text)

        # Step 3: Open Notepad
        print("Opening Notepad...")
        subprocess.Popen("notepad.exe")

        # Step 4: Wait for Notepad to open and become the active window
        print("Waiting for 2 seconds...")
        time.sleep(2)

        # Step 5: Paste the content using the 'Ctrl+V' keyboard shortcut
        print("Pasting the essay...")
        pyautogui.hotkey('ctrl', 'v')
        
        return f"Successfully pasted an essay about '{topic}' in Notepad."
    except Exception as e:
        return f"An error occurred: {str(e)}"
    
def summarize_text(text_to_summarize: str):
    """
    Takes a string of text and generates a concise summary.
    """
    try:
        response = client.chat.completions.create(
            model="llama3-8b-8192", # Use the fast model for summarization
            messages=[
                {"role": "system", "content": "You are an expert summarization assistant."},
                {"role": "user", "content": f"Please provide a concise, bullet-point summary of the following text:\n\n{text_to_summarize}"}
            ],
            temperature=0.2,
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Error summarizing text with Groq: {e}")
        return "Sorry, I was unable to generate a summary."