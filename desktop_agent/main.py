# # main.py
# import uvicorn
# import threading
# import multiprocessing
# from server.api import app
# from gui_app import ChatApplication

# def run_server():
#     """Runs the FastAPI server in a separate thread."""
#     uvicorn.run(app, host="127.0.0.1", port=8000)

# if __name__ == "__main__":
#     # --- 2. ADD THIS LINE ---
#     # This is essential for multiprocessing to work in a packaged .exe
#     multiprocessing.freeze_support()

#     # Run the FastAPI server in a daemon thread
#     server_thread = threading.Thread(target=run_server)
#     server_thread.daemon = True
#     server_thread.start()

#     # Create and run the Tkinter GUI application
#     gui = ChatApplication()
#     gui.mainloop()
# desktop_agent/main.py
# desktop_agent/main.py
import uvicorn
import threading
from server.api import app
from gui_app import ChatApplication # <-- Re-add the import for the GUI

def run_server():
    """Runs the FastAPI server in a separate thread."""
    # Host on 0.0.0.0 to keep it accessible on your local network
    uvicorn.run(app, host="0.0.0.0", port=8000)

if __name__ == "__main__":
    # Run the FastAPI server in a background daemon thread
    server_thread = threading.Thread(target=run_server)
    server_thread.daemon = True
    server_thread.start()

    # --- ADD THIS BACK ---
    # Create and run the Tkinter GUI application in the main thread
    print("Launching Desktop Chatbox...")
    gui = ChatApplication()
    gui.mainloop()