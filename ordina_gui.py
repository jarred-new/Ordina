import tkinter as tk
from tkinter import ttk
from tkinter import simpledialog

class OrdinaGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Ordina")
        self.geometry("520x380")
        self.minsize(460, 340)
        self.resizable(True, True)

        self._configure_style()
        self._create_widgets()

    def _configure_style(self):
        style = ttk.Style(self)
        style.theme_use("clam")

        style.configure(".", background="#f4f6f8", foreground="#20242a")
        style.configure(
            "App.TFrame",
            background="#f4f6f8",
        )
        style.configure(
            "Card.TFrame",
            background="#ffffff",
            relief="solid",
            borderwidth=1,
        )
        style.configure(
            "Title.TLabel",
            background="#f4f6f8",
            foreground="#1f2933",
            font=("Segoe UI", 28, "bold"),
        )
        style.configure(
            "Subtitle.TLabel",
            background="#ffffff",
            foreground="#52606d",
            font=("Segoe UI", 12),
        )
        style.configure(
            "Action.TButton",
            background="#ffffff",
            foreground="#20242a",
            borderwidth=1,
            focusthickness=1,
            padding=(16, 12),
            font=("Segoe UI", 11),
        )
        style.map(
            "Action.TButton",
            background=[
                ("pressed", "#e7edf3"),
                ("active", "#edf3f8"),
            ],
            foreground=[
                ("disabled", "#9aa5b1"),
            ],
        )
        style.configure(
            "Status.TLabel",
            background="#f4f6f8",
            foreground="#7b8794",
            font=("Segoe UI", 9),
        )

    def _create_widgets(self):
        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)

        header = ttk.Frame(self, style="App.TFrame")
        header.grid(row=0, column=0, sticky="ew", padx=32, pady=(24, 12))

        self.title_label = ttk.Label(
            header,
            text="Ordina",
            style="Title.TLabel",
        )
        self.title_label.pack(anchor="w")

        content = ttk.Frame(
            self,
            style="Card.TFrame",
            padding=24,
        )
        content.grid(row=1, column=0, sticky="nsew", padx=32, pady=(8, 16))
        content.columnconfigure(0, weight=1)

        self.subtitle_label = ttk.Label(
            content,
            text="What do you want to do?",
            style="Subtitle.TLabel",
        )
        self.subtitle_label.grid(row=0, column=0, sticky="w", pady=(0, 18))

        self.buttons_frame = ttk.Frame(content, style="Card.TFrame")
        self.buttons_frame.grid(row=1, column=0, sticky="ew")
        self.buttons_frame.columnconfigure(0, weight=1)

        self.categorize_button1 = ttk.Button(
            self.buttons_frame,
            text="Categorize Images and Sort",
            style="Action.TButton",
        )
        self.categorize_button1.grid(row=0, column=0, sticky="ew", pady=(0, 10))

        self.categorize_button2 = ttk.Button(
            self.buttons_frame,
            text="Categorize Images and Print",
            style="Action.TButton",
        )
        self.categorize_button2.grid(row=1, column=0, sticky="ew", pady=(0, 10))
        
        self.categorize_button3 = ttk.Button(
            self.buttons_frame,
            text="Categorize a Single Image File",
            style="Action.TButton",
        )
        self.categorize_button3.grid(row=2, column=0, sticky="ew")

        self.status_label = ttk.Label(
            self,
            text="Ready",
            style="Status.TLabel",
        )
        self.status_label.grid(
            row=2,
            column=0,
            sticky="ew",
            padx=32,
            pady=(0, 16),
        )
        
        
class CategorizeOne(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        
        self.title("Categorize Images and Sort")
        self.geometry("420x280")
        self.resizable(True, True)
        
        self._configure_style()
        self._create_widgets()
        
    def _configure_style(self):
        style = ttk.Style(self)
        style.theme_use("clam")

        style.configure(".", background="#f4f6f8", foreground="#20242a")
        style.configure(
            "App.TFrame",
            background="#f4f6f8",
        )
        style.configure(
            "Card.TFrame",
            background="#ffffff",
            relief="solid",
            borderwidth=1,
        )
        style.configure(
            "Title.TLabel",
            background="#f4f6f8",
            foreground="#1f2933",
            font=("Segoe UI", 28, "bold"),
        )
        style.configure(
            "Subtitle.TLabel",
            background="#ffffff",
            foreground="#52606d",
            font=("Segoe UI", 12),
        )
        style.configure(
            "Action.TButton",
            background="#ffffff",
            foreground="#20242a",
            borderwidth=1,
            focusthickness=1,
            padding=(16, 12),
            font=("Segoe UI", 11),
        )
        style.map(
            "Action.TButton",
            background=[
                ("pressed", "#e7edf3"),
                ("active", "#edf3f8"),
            ],
            foreground=[
                ("disabled", "#9aa5b1"),
            ],
        )
        style.configure(
            "Status.TLabel",
            background="#f4f6f8",
            foreground="#7b8794",
            font=("Segoe UI", 9),
        )
        
    def _create_widgets(self):
        contentOpenFolder = ttk.Frame(
            self,
            style="Card.TFrame",
            padding=24,
        )
        contentOpenFolder.pack(fill="x", padx=10, pady=10)
        contentOpenFolder.columnconfigure(0, weight=2)
        
        self.inputPath = ttk.Entry(contentOpenFolder, style="Action.TButton")
        self.inputPath.grid(row=0, column=0, sticky="w")
        
        self.inputBrowse = ttk.Button(contentOpenFolder, text="...", style="Action.TButton")
        self.inputBrowse.grid(row=0, column=1, sticky="e")
        
        