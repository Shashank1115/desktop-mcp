# agent_tools/system/shell.py
import subprocess
import time 

def run_shell_command(command: str):
    """
    Executes a shell command and returns its output.
    SECURITY WARNING: This tool is extremely powerful and can modify or delete files.
    Use with caution.
    """
    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            check=False  # Do not raise exception on non-zero exit codes
        )
        output = ""
        if result.stdout:
            output += f"STDOUT:\n{result.stdout}\n"
        if result.stderr:
            output += f"STDERR:\n{result.stderr}\n"
        
        return output if output else "Command executed with no output."
    except Exception as e:
        return f"Failed to execute command '{command}': {str(e)}"
def sleep(seconds: float):
    """Waits for a specified number of seconds before the next action."""
    try:
        if seconds <= 0:
            return "Wait duration must be positive."
        time.sleep(seconds)
        return f"Waited for {seconds} seconds."
    except Exception as e:
        return f"Error during wait: {str(e)}"