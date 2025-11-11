# agent_tools/desktop/window.py
import pygetwindow as gw
import multiprocessing

# ==============================================================================
# 1. TOP-LEVEL TASK FUNCTIONS
# ==============================================================================

def _task_list_windows():
    """Gets all window titles."""
    titles = [window.title for window in gw.getAllWindows() if window.title]
    return "Open windows:\n" + "\n".join(titles) if titles else "No open windows with titles found."

def _task_get_active_window():
    """Gets the active window title."""
    active_window = gw.getActiveWindow()
    return f"Active window is: '{active_window.title}'" if active_window else "No active window found."

def _task_focus_window(title: str):
    """Focuses on a window by title."""
    windows = gw.getWindowsWithTitle(title)
    if windows:
        windows[0].activate()
        return f"Successfully focused on window: '{title}'"
    return f"Error: No window with title '{title}' found."

def _task_close_window(title: str):
    """Closes a window by title."""
    windows = [win for win in gw.getAllWindows() if title.lower() in win.title.lower()]
    if windows:
        windows[0].close()
        return f"Successfully closed window containing title: '{title}'"
    return f"Error: No window with title containing '{title}' found."

# ==============================================================================
# 2. GENERIC PROCESS WORKER & TIMEOUT WRAPPER
# ==============================================================================

def _process_worker(queue, target_func, args, kwargs):
    """A generic worker that runs a target function and puts the result in a queue."""
    # --- CORRECTED: Use standard Python try/except syntax ---
    try:
        result = target_func(*args, **kwargs)
        queue.put(result)
    except Exception as e:
        queue.put(e)

def _run_with_timeout(func, args=(), kwargs={}):
    """Runs a given function with a 5-second timeout."""
    q = multiprocessing.Queue()
    # --- CORRECTED: Pass the correct top-level worker function ---
    p = multiprocessing.Process(target=_process_worker, args=(q, func, args, kwargs))
    p.start()
    p.join(timeout=5)

    if p.is_alive():
        p.terminate()
        p.join()
        return "Error: The window operation timed out."

    result = q.get()
    if isinstance(result, Exception):
        return f"Error during window operation: {str(result)}"
    return result

# ==============================================================================
# 3. FINAL TOOL FUNCTIONS (What the agent calls)
# ==============================================================================

def list_all_window_titles():
    return _run_with_timeout(_task_list_windows)

def get_active_window_title():
    return _run_with_timeout(_task_get_active_window)

def focus_window_by_title(title: str):
    return _run_with_timeout(_task_focus_window, args=(title,))

def close_window_by_title(title: str):
    return _run_with_timeout(_task_close_window, args=(title,))