import tkinter as tk
from tkinter import filedialog, scrolledtext
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
import hashlib

class HashCalculatorApp(ttk.Window):
    def __init__(self):
        # Initialize the main window with a modern theme
        # Other themes to try: 'superhero', 'minty', 'litera', 'pulse'
        super().__init__(themename="cyborg") 
        self.title("Cryptographic Hash Calculator")
        self.geometry("600x650")

        # --- Main Frame ---
        main_frame = ttk.Frame(self, padding="20")
        main_frame.pack(fill=BOTH, expand=YES)

        # --- Title Label ---
        title_label = ttk.Label(main_frame, text="Hash Calculator 🔐", font=("Helvetica", 24, "bold"), bootstyle=PRIMARY)
        title_label.pack(pady=(0, 20))

        # --- Algorithm Selection ---
        algo_frame = ttk.Frame(main_frame)
        algo_frame.pack(pady=10, fill=X)
        ttk.Label(algo_frame, text="Algorithm:", font=("Helvetica", 12)).pack(side=LEFT, padx=(0, 10))
        
        self.algorithm = tk.StringVar(value="sha256")
        algorithms = ["md5", "sha1", "sha256", "sha512"]
        for algo in algorithms:
            rb = ttk.Radiobutton(algo_frame, text=algo.upper(), value=algo, variable=self.algorithm, bootstyle="primary-toolbutton")
            rb.pack(side=LEFT, padx=5, fill=X, expand=YES)

        # --- Input Selection (Tabs) ---
        notebook = ttk.Notebook(main_frame, bootstyle="primary")
        notebook.pack(pady=20, fill=BOTH, expand=YES)

        # -- Text Input Tab --
        text_tab = ttk.Frame(notebook, padding=10)
        notebook.add(text_tab, text="Hash Text")
        
        self.text_input = scrolledtext.ScrolledText(text_tab, height=5, font=("Helvetica", 10))
        self.text_input.pack(fill=BOTH, expand=YES, pady=(0, 10))
        
        text_hash_button = ttk.Button(text_tab, text="Calculate Text Hash", command=self.calculate_text_hash, bootstyle=SUCCESS)
        text_hash_button.pack()

        # -- File Input Tab --
        file_tab = ttk.Frame(notebook, padding=10)
        notebook.add(file_tab, text="Hash File")

        self.file_path_label = ttk.Label(file_tab, text="No file selected", font=("Helvetica", 10, "italic"))
        self.file_path_label.pack(pady=10)
        
        select_file_button = ttk.Button(file_tab, text="Select File", command=self.select_file, bootstyle=INFO)
        select_file_button.pack(pady=10)
        
        self.file_hash_button = ttk.Button(file_tab, text="Calculate File Hash", command=self.calculate_file_hash, state=DISABLED)
        self.file_hash_button.pack()

        # --- Results Display ---
        ttk.Label(main_frame, text="Hash Result:", font=("Helvetica", 14, "bold")).pack(pady=(20, 5))
        self.result_text = scrolledtext.ScrolledText(main_frame, height=4, font=("Courier", 11), state=DISABLED)
        self.result_text.pack(fill=X, expand=YES)

        self.selected_file = ""

    def select_file(self):
        """Opens a dialog to select a file."""
        filepath = filedialog.askopenfilename()
        if filepath:
            self.selected_file = filepath
            # Display just the filename, not the full path
            filename = filepath.split('/')[-1]
            self.file_path_label.config(text=filename)
            self.file_hash_button.config(state=NORMAL)

    def calculate_text_hash(self):
        """Calculates and displays the hash for the input text."""
        input_text = self.text_input.get("1.0", tk.END).strip()
        if not input_text:
            self.display_result("Error: Input text is empty.")
            return
        
        data_to_hash = input_text.encode('utf-8')
        hash_result = self.get_hash(data_to_hash)
        self.display_result(hash_result)

    def calculate_file_hash(self):
        """Calculates and displays the hash for the selected file."""
        if not self.selected_file:
            self.display_result("Error: No file selected.")
            return
            
        try:
            with open(self.selected_file, "rb") as f:
                hasher = hashlib.new(self.algorithm.get())
                # Read file in chunks for efficiency with large files
                while chunk := f.read(4096):
                    hasher.update(chunk)
                hash_result = hasher.hexdigest()
                self.display_result(hash_result)
        except Exception as e:
            self.display_result(f"Error: {e}")

    def get_hash(self, data):
        """Helper function to perform the hashing."""
        try:
            hasher = hashlib.new(self.algorithm.get())
            hasher.update(data)
            return hasher.hexdigest()
        except ValueError:
            return "Invalid hash algorithm selected."

    def display_result(self, text):
        """Displays text in the result box."""
        self.result_text.config(state=NORMAL)
        self.result_text.delete("1.0", tk.END)
        self.result_text.insert("1.0", text)
        self.result_text.config(state=DISABLED)

if __name__ == "__main__":
    app = HashCalculatorApp()
    app.mainloop()