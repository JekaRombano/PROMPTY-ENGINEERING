"""
openai_api_key_gui.py

A self-contained Tkinter GUI to securely capture an OpenAI API key and persist it to a .env file.
Features:
- Input field (masked by default) for API key entry
- Show/Hide toggle to reveal the key
- Create button to save to .env with overwrite confirmation
- Clear button to reset input
- Status label for success/error messages
- Cross-platform (Windows, macOS, Linux) using Python 3.x standard library
Usage: Run the script, enter your API key, and click 'Create' to save it.
"""

import os
import tkinter as tk
from tkinter import messagebox
import Main
ENV_FILENAME = ".env"

def main():
    """Main GUI application setup."""
    root = tk.Tk()
    root.title("OpenAI API Key Manager")
    root.resizable(False, False)

    def create_env_file(api_key, status_label):
        """Write the API key to .env file, handling overwrite logic."""
        if not api_key.strip():
            status_label.config(text="ERROR: API key cannot be empty.")
            return

        try:
            if os.path.exists(ENV_FILENAME):
            
                if not confirm_overwrite():
                    status_label.config(text="Operation cancelled by user.")
                    return

            with open(ENV_FILENAME, "w", encoding="utf-8") as f:
                f.write(f"OPENAI_API_KEY={api_key}\n")
                

            status_label.config(text="SUCCESS: .env updated with OPENAI_API_KEY.")
           
            root.destroy()
            Main.launch()   
            
        except Exception as e:
            status_label.config(text=f"ERROR: {str(e)}")

    def confirm_overwrite():
        """Display modal confirmation if .env already exists."""
        return messagebox.askyesno(
            "Confirm Overwrite",
            "A .env file already exists. Overwrite it with the new OPENAI_API_KEY?"
        )

    def toggle_show_key(entry, var):
        """Toggle masking of the API key entry."""
        if var.get():
            entry.config(show="")
        else:
            entry.config(show="*")

    def clear_input(entry, status_label):
        """Clear the input field and reset status."""
        entry.delete(0, tk.END)
        status_label.config(text="")

    # API Key label and entry
    tk.Label(root, text="Enter OpenAI API Key:").grid(row=0, column=0, padx=10, pady=10, sticky="w")
    api_entry = tk.Entry(root, width=40, show="*")
    api_entry.grid(row=0, column=1, padx=10, pady=10)

    # Show/Hide checkbox
    show_var = tk.BooleanVar(value=False)
    tk.Checkbutton(root, text="Show Key", variable=show_var,
                   command=lambda: toggle_show_key(api_entry, show_var)).grid(row=1, column=1, sticky="w", padx=10)

    # Status label
    status_label = tk.Label(root, text="", fg="green")
    status_label.grid(row=3, column=0, columnspan=2, padx=10, pady=5, sticky="w")

    # Buttons: Create and Clear
    tk.Button(root, text="Create", width=12,
              command=lambda: create_env_file(api_entry.get(), status_label)).grid(row=2, column=0, padx=10, pady=10)
    tk.Button(root, text="Clear", width=12,
              command=lambda: clear_input(api_entry, status_label)).grid(row=2, column=1, padx=10, pady=10, sticky="w")

    root.mainloop()
