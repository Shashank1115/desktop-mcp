    # agent_tools/filesystem/files.py
import os
from pathlib import Path
import fitz  
from groq import Groq
import config
import zipfile

def list_directory(path: str = "."):
    """
    Lists all files and subdirectories in a given directory path.
    Defaults to the current directory.
    """
    try:
        entries = os.listdir(path)
        if not entries:
            return "The directory is empty."
        return f"Contents of '{path}':\n" + "\n".join(entries)
    except FileNotFoundError:
        return f"Error: The path '{path}' does not exist."
    except Exception as e:
        return f"An unexpected error occurred: {str(e)}"
def create_folder(path: str):
    """Creates a new directory at the specified path."""
    try:
        os.makedirs(path, exist_ok=True)
        return f"Successfully created folder at '{path}'."
    except Exception as e:
        return f"Error creating folder: {str(e)}"
    
def change_directory(path: str):
    """Changes the current working directory to the specified path."""
    try:
        os.chdir(path)
        return f"Successfully changed directory to '{path}'."
    except FileNotFoundError:
        return f"Error: The path '{path}' does not exist."
    except Exception as e:
        return f"Error changing directory: {str(e)}"

def get_current_directory():
    """Gets the current working directory."""
    try:
        return f"Current working directory is: {os.getcwd()}"
    except Exception as e:
        return f"Error getting current directory: {str(e)}"

def read_file(path: str):
    """Reads the content of a specified text file."""
    try:
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        return f"Content of '{path}':\n---\n{content}\n---"
    except FileNotFoundError:
        return f"Error: The file '{path}' was not found."
    except Exception as e:
        return f"Error reading file: {str(e)}"
def get_special_folder_path(folder_name: str):
    """
    Gets the absolute path to a special user folder like Desktop, Documents, or Screenshots.
    """
    try:
        # Find the user's home directory
        home_dir = Path.home()
        # Look for common variations of the Screenshots folder
        possible_paths = [
            home_dir / "Pictures" / "Screenshots",
            home_dir / "OneDrive" / "Pictures" / "Screenshots",
            home_dir / "Desktop",
            home_dir / "Documents"
        ]
        
        # Find the path for the requested folder name (case-insensitive)
        target_path = next((p for p in possible_paths if folder_name.lower() in str(p).lower()), None)

        if target_path and target_path.exists():
            return str(target_path)
        else:
            return f"Error: Could not automatically find the '{folder_name}' folder."
    except Exception as e:
        return f"Error finding special folder: {str(e)}"
def summarize_pdf(path: str, summary_length: str = "a few bullet points"):
    """
    Reads the text content of a PDF file and returns a summary of a specified length.
    """
    try:
        # Step 1: Extract text from the PDF
        doc = fitz.open(path)
        full_text = ""
        for page in doc:
            full_text += page.get_text()
        doc.close()

        if not full_text.strip():
            return "Error: Could not extract any text from the PDF. It might be an image-only file."

        # Step 2: Summarize the text with Groq, using the new length parameter
        client = Groq(api_key=config.GROQ_API_KEY)
        # The user's requested length is now part of the prompt
        prompt = f"Please provide a summary of the following document in exactly {summary_length}:\n\n{full_text[:4000]}"
        
        response = client.chat.completions.create(
            model="llama3-8b-8192",
            messages=[
                {"role": "system", "content": "You are a helpful summarization assistant."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.2,
        )
        summary = response.choices[0].message.content
        return f"Summary of '{os.path.basename(path)}':\n{summary}"

    except FileNotFoundError:
        return f"Error: The file '{path}' was not found."
    except Exception as e:
        return f"An unexpected error occurred while processing the PDF: {str(e)}"
    
def find_and_read_project_file(filename: str):
    """
    Finds a file within the project directory and reads its content.
    The project root is identified by the presence of the 'main.py' file.
    """
    try:
        # Start searching from the current script's directory
        start_path = os.path.dirname(os.path.abspath(__file__))
        project_root = None
        current_path = start_path
        # Go up the directory tree until we find 'main.py'
        for _ in range(5): # Limit search to 5 levels up
            if "main.py" in os.listdir(current_path):
                project_root = current_path
                break
            current_path = os.path.dirname(current_path)
        
        if not project_root:
            return "Error: Could not find the project's root directory."

        file_path = os.path.join(project_root, filename)
        if not os.path.exists(file_path):
            return f"Error: File '{filename}' not found in project directory."
            
        return read_file(file_path)
    except Exception as e:
        return f"Error finding and reading project file: {str(e)}"
def write_to_file(path: str, content: str):
    """Writes the given content to a file at the specified path."""
    try:
        # Get the directory and create it if it doesn't exist
        directory = os.path.dirname(path)
        if not os.path.exists(directory):
            os.makedirs(directory)
            
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        return f"Successfully wrote content to '{path}'."
    except Exception as e:
        return f"Error writing to file: {str(e)}"
def unzip_file(zip_path: str, extract_to: str):
    """Unzips a .zip file to a specified directory."""
    try:
        if not os.path.exists(zip_path):
            return f"Error: Zip file not found at '{zip_path}'."

        if not os.path.exists(extract_to):
            os.makedirs(extract_to)
        
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(extract_to)
        
        return f"Successfully unzipped '{zip_path}' to '{extract_to}'."
    except Exception as e:
        return f"Error unzipping file: {str(e)}"