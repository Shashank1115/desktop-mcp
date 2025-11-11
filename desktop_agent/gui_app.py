# gui_app.py
import tkinter as tk
from tkinter import scrolledtext
import requests
import json

class ChatApplication(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Desktop Agent")
        self.geometry("500x600")

        self.conversation_history = []

        self.chat_log = scrolledtext.ScrolledText(self, state='disabled', wrap=tk.WORD, font=("Arial", 10))
        self.chat_log.pack(padx=10, pady=10, expand=True, fill='both')

        self.entry_box = tk.Entry(self, font=("Arial", 12))
        self.entry_box.pack(padx=10, pady=(0, 5), fill='x')
        self.entry_box.bind("<Return>", self.send_prompt)

        self.send_button = tk.Button(self, text="Send", command=self.send_prompt, font=("Arial", 10, "bold"))
        self.send_button.pack(padx=10, pady=(0, 10), fill='x')
        
        self.add_message_to_log("Agent: Hello! How can I help you today?")
        # Add initial greeting to history for context
        self.conversation_history.append({"role": "assistant", "content": "Hello! How can I help you today?"})


    def add_message_to_log(self, message):
        """Just adds a message to the visual log, does not affect history."""
        self.chat_log.config(state='normal')
        self.chat_log.insert(tk.END, message + "\n\n")
        self.chat_log.config(state='disabled')
        self.chat_log.yview(tk.END)

    def send_prompt(self, event=None):
        prompt = self.entry_box.get()
        if not prompt:
            return
        
        self.add_message_to_log("You: " + prompt)
        self.entry_box.delete(0, tk.END)

        # Add user's prompt to the history before sending
        self.conversation_history.append({"role": "user", "content": prompt})
        
        try:
            payload = {"command": prompt, "history": self.conversation_history[:-1]} # Send history *before* this turn
            response = requests.post(
                "http://127.0.0.1:8000/api/execute-command",
                json=payload
            )
            response.raise_for_status()
            
            data = response.json()
            
            # --- MODIFIED: Separate the result for display from the plan for memory ---
            agent_result_for_display = data.get("result", "No result found.")
            agent_plan_for_history = data.get("plan", {}) # Get the clean JSON plan
            
            self.add_message_to_log("Agent: " + agent_result_for_display)

            # Add the clean plan to the conversation history for the AI's memory
            # We convert the plan back to a string so it's in the correct format
            self.conversation_history.append({"role": "assistant", "content": json.dumps(agent_plan_for_history)})

            # Keep the history from getting too long
            if len(self.conversation_history) > 20:
                self.conversation_history = self.conversation_history[-20:]

        except requests.exceptions.RequestException as e:
            self.add_message_to_log(f"Agent Error: Error connecting to agent server: {e}")