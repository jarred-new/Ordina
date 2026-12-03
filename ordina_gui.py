import tkinter as tk
from tkinter import filedialog, messagebox, ttk, simpledialog
import threading
from pathlib import Path
from tkinter.scrolledtext import ScrolledText

from PIL import Image, ImageOps, ImageTk

from test_image import TestImages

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
            text="Categorize Images and Print Labels",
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
    def __init__(
        self,
        parent,
        on_sort,
        input_folder,
        output_folder,
        categories,
    ):
        super().__init__(parent)

        self.title("Categorize Images and Sort")
        self.geometry("760x650")
        self.minsize(680, 580)
        self.transient(parent)
        self.protocol("WM_DELETE_WINDOW", self._close_window)

        self.on_sort = on_sort
        self._sorting = False
        self.categories = {
            name: list(objects) for name, objects in categories.items()
        }
        self.input_folder = tk.StringVar(value=input_folder)
        self.output_folder = tk.StringVar(value=output_folder)

        self._configure_style()
        self._create_widgets()
        self._refresh_categories()
        self.grab_set()

    def _configure_style(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure(".", background="#f4f6f8", foreground="#20242a")
        style.configure("App.TFrame", background="#f4f6f8")
        style.configure(
            "Title.TLabel",
            background="#f4f6f8",
            foreground="#1f2933",
            font=("Segoe UI", 20, "bold"),
        )
        style.configure(
            "Section.TLabel",
            background="#f4f6f8",
            foreground="#20242a",
            font=("Segoe UI", 11, "bold"),
        )
        style.configure(
            "Hint.TLabel",
            background="#f4f6f8",
            foreground="#52606d",
            font=("Segoe UI", 9),
        )
        style.configure(
            "Action.TButton",
            padding=(12, 8),
            font=("Segoe UI", 10),
        )

    def _create_widgets(self):
        content = ttk.Frame(self, style="App.TFrame", padding=20)
        content.pack(fill="both", expand=True)
        content.columnconfigure(1, weight=1)
        ttk.Label(
            content,
            text="Categorize Images and Sort",
            style="Title.TLabel",
        ).grid(row=0, column=0, columnspan=3, sticky="w", pady=(0, 16))

        ttk.Label(content, text="Images folder", style="Section.TLabel").grid(
            row=1, column=0, sticky="w", padx=(0, 12), pady=5
        )
        ttk.Entry(content, textvariable=self.input_folder).grid(
            row=1, column=1, sticky="ew", pady=5
        )
        ttk.Button(
            content,
            text="Browse...",
            style="Action.TButton",
            command=self._browse_input,
        ).grid(row=1, column=2, padx=(8, 0), pady=5)

        ttk.Label(content, text="Output folder", style="Section.TLabel").grid(
            row=2, column=0, sticky="w", padx=(0, 12), pady=5
        )
        ttk.Entry(content, textvariable=self.output_folder).grid(
            row=2, column=1, sticky="ew", pady=5
        )
        ttk.Button(
            content,
            text="Browse...",
            style="Action.TButton",
            command=self._browse_output,
        ).grid(row=2, column=2, padx=(8, 0), pady=5)

        ttk.Label(
            content,
            text="Categories and objects",
            style="Section.TLabel",
        ).grid(row=3, column=0, columnspan=3, sticky="w", pady=(18, 4))
        ttk.Label(
            content,
            text=(
                "Objects are comma-separated names/keywords the detector should match.\n"
                "Supports common camera RAW files such as CR2, CR3, NEF, ARW, DNG, RAF, ORF, and RW2."
            ),
            style="Hint.TLabel",
        ).grid(row=4, column=0, columnspan=3, sticky="nw")

        category_panel = ttk.Frame(content, style="App.TFrame")
        category_panel.grid(row=5, column=0, columnspan=3, sticky="nsew", pady=8)
        category_panel.columnconfigure(0, weight=1)
        category_panel.columnconfigure(1, weight=2)
        category_panel.rowconfigure(0, weight=1)
        content.rowconfigure(5, weight=1)

        list_frame = ttk.Frame(category_panel, style="App.TFrame")
        list_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 12))
        list_frame.rowconfigure(0, weight=1)
        list_frame.columnconfigure(0, weight=1)
        self.category_list = tk.Listbox(
            list_frame,
            exportselection=False,
            height=8,
            activestyle="none",
        )
        self.category_list.grid(row=0, column=0, sticky="nsew")
        scrollbar = ttk.Scrollbar(
            list_frame,
            orient="vertical",
            command=self.category_list.yview,
        )
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.category_list.configure(yscrollcommand=scrollbar.set)
        self.category_list.bind("<<ListboxSelect>>", self._select_category)

        editor = ttk.Frame(category_panel, style="App.TFrame")
        editor.grid(row=0, column=1, sticky="new")
        editor.columnconfigure(0, weight=1)
        ttk.Label(editor, text="Category name", style="Section.TLabel").grid(
            row=0, column=0, sticky="w"
        )
        self.category_name = ttk.Entry(editor)
        self.category_name.grid(row=1, column=0, sticky="ew", pady=(3, 10))
        ttk.Label(editor, text="Objects / keywords", style="Section.TLabel").grid(
            row=2, column=0, sticky="w"
        )
        self.object_names = ttk.Entry(editor)
        self.object_names.grid(row=3, column=0, sticky="ew", pady=(3, 10))

        editor_buttons = ttk.Frame(editor, style="App.TFrame")
        editor_buttons.grid(row=4, column=0, sticky="ew")
        ttk.Button(
            editor_buttons,
            text="Add / Update",
            command=self._save_category,
        ).pack(side="left")
        ttk.Button(
            editor_buttons,
            text="Remove",
            command=self._remove_category,
        ).pack(side="left", padx=(8, 0))
        ttk.Button(
            editor_buttons,
            text="Clear",
            command=self._clear_category_fields,
        ).pack(side="left", padx=(8, 0))

        ttk.Label(
            content,
            text="Images are copied into subfolders named after their matched category.",
            style="Hint.TLabel",
        ).grid(row=6, column=0, columnspan=3, sticky="w", pady=(8, 10))
        self.status_label = ttk.Label(
            content,
            text="Ready",
            style="Hint.TLabel",
        )
        self.status_label.grid(row=7, column=0, columnspan=2, sticky="w")
        self.sort_button = ttk.Button(
            content,
            text="Sort images",
            style="Action.TButton",
            command=self._start_sort,
        )
        self.sort_button.grid(row=7, column=2, sticky="e")

    def _browse_input(self):
        selected = filedialog.askdirectory(
            parent=self,
            title="Choose the folder containing images",
            initialdir=self.input_folder.get() or None,
        )
        if selected:
            self.input_folder.set(selected)

    def _browse_output(self):
        selected = filedialog.askdirectory(
            parent=self,
            title="Choose where categorized images will be copied",
            initialdir=self.output_folder.get() or None,
        )
        if selected:
            self.output_folder.set(selected)

    def _refresh_categories(self, selected_name=None):
        self.category_list.delete(0, tk.END)
        self.category_names = list(self.categories)
        for name in self.category_names:
            self.category_list.insert(tk.END, name)
        if selected_name in self.category_names:
            index = self.category_names.index(selected_name)
            self.category_list.selection_set(index)
            self.category_list.activate(index)

    def _select_category(self, event):
        selection = event.widget.curselection()
        if not selection:
            return
        name = self.category_names[selection[0]]
        self.category_name.delete(0, tk.END)
        self.category_name.insert(0, name)
        self.object_names.delete(0, tk.END)
        self.object_names.insert(0, ", ".join(self.categories[name]))

    def _save_category(self):
        name = self.category_name.get().strip()
        objects = [
            item.strip()
            for item in self.object_names.get().split(",")
            if item.strip()
        ]
        if not name or not objects:
            messagebox.showwarning(
                "Category required",
                "Enter a category name and at least one object or keyword.",
                parent=self,
            )
            return
        if (
            any(character in name for character in '<>:"/\\|?*')
            or name.endswith((".", " "))
        ):
            messagebox.showwarning(
                "Invalid category name",
                "Category names cannot contain path separators or invalid "
                "filename characters.",
                parent=self,
            )
            return
        selected = self.category_list.curselection()
        previous_name = (
            self.category_names[selected[0]] if selected else None
        )
        duplicate = next(
            (
                existing
                for existing in self.categories
                if existing.casefold() == name.casefold()
                and existing != previous_name
            ),
            None,
        )
        if duplicate:
            messagebox.showwarning(
                "Duplicate category",
                f"A category named '{duplicate}' already exists.",
                parent=self,
            )
            return

        if previous_name is not None:
            del self.categories[previous_name]
        self.categories[name] = objects
        self._refresh_categories(name)

    def _remove_category(self):
        selection = self.category_list.curselection()
        if not selection:
            return
        name = self.category_names[selection[0]]
        del self.categories[name]
        self._refresh_categories()
        self._clear_category_fields()

    def _clear_category_fields(self):
        self.category_list.selection_clear(0, tk.END)
        self.category_name.delete(0, tk.END)
        self.object_names.delete(0, tk.END)

    def _start_sort(self):
        source = self.input_folder.get().strip()
        destination = self.output_folder.get().strip()
        if not source or not destination:
            messagebox.showwarning(
                "Folders required",
                "Choose both an images folder and an output folder.",
                parent=self,
            )
            return
        
        if not self.categories:
            messagebox.showwarning(
                "Categories required",
                "Add at least one category with one or more objects.",
                parent=self,
            )
            return
        elif Path(source).resolve() == Path(destination).resolve():
            messagebox.showwarning(
                "Folders cannot be the same",
                "The images folder and output folder must be different.",
                parent=self,
            )
            return
        elif not Path(source).is_dir():
            messagebox.showwarning(
                "Invalid images folder",
                f"The images folder does not exist or is not a directory:\n{source}",
                parent=self,
            )
            return
        
        if not Path(destination).is_dir():
            if messagebox.askyesno(
                "Create output folder?",
                f"The output folder does not exist. Would you like to create it?\n{destination}",
                parent=self,
            ):
                try:
                    Path(destination).mkdir(parents=True, exist_ok=True)
                except OSError as error:
                    messagebox.showerror(
                        "Could not create output folder",
                        str(error),
                        parent=self,
                    )
                    return
            else:
                return

        settings = {
            "input_folder": source,
            "output_folder": destination,
            "categories": {
                name: list(objects) for name, objects in self.categories.items()
            },
        }
        self._sorting = True
        self.sort_button.configure(state="disabled")
        self.status_label.configure(text="Sorting images...")
        threading.Thread(
            target=self._sort_worker,
            args=(settings,),
            daemon=True,
        ).start()

    def _sort_worker(self, settings):
        try:
            results = self.on_sort(settings)
        except Exception as error:
            self.after(0, self._sort_failed, str(error))
        else:
            self.after(0, self._sort_completed, len(results))

    def _sort_failed(self, error):
        self._sorting = False
        self.sort_button.configure(state="normal")
        self.status_label.configure(text="Sorting failed")
        messagebox.showerror("Could not sort images", error, parent=self)

    def _sort_completed(self, count):
        self._sorting = False
        self.sort_button.configure(state="normal")
        self.status_label.configure(text=f"Done - {count} image(s) categorized")
        messagebox.showinfo(
            "Sorting complete",
            f"Categorization finished. {count} image(s) were copied.",
            parent=self,
        )


    def _close_window(self):
        if self._sorting:
            messagebox.showinfo(
                "Sorting in progress",
                "Please wait for sorting to finish before closing this window.",
                parent=self,
            )
            return
        self.destroy()

class CategorizeTwo(tk.Toplevel):
    def __init__(
        self,
        parent,
        on_export,
        input_folder,
        output_folder,
        categories,
    ):
        super().__init__(parent)

        self.title("Categorize Images and Print Labels")
        self.geometry("760x650")
        self.minsize(680, 580)
        self.transient(parent)
        self.protocol("WM_DELETE_WINDOW", self._close_window)

        self.on_export = on_export
        self._sorting = False
        self.categories = {
            name: list(objects) for name, objects in categories.items()
        }
        self.input_folder = tk.StringVar(value=input_folder)
        self.output_folder = tk.StringVar(value=output_folder)
        self.output_format = tk.StringVar(value="PDF")

        self._configure_style()
        self._create_widgets()
        self._refresh_categories()
        self.grab_set()

    def _configure_style(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure(".", background="#f4f6f8", foreground="#20242a")
        style.configure("App.TFrame", background="#f4f6f8")
        style.configure(
            "Title.TLabel",
            background="#f4f6f8",
            foreground="#1f2933",
            font=("Segoe UI", 20, "bold"),
        )
        style.configure(
            "Section.TLabel",
            background="#f4f6f8",
            foreground="#20242a",
            font=("Segoe UI", 11, "bold"),
        )
        style.configure(
            "Hint.TLabel",
            background="#f4f6f8",
            foreground="#52606d",
            font=("Segoe UI", 9),
        )
        style.configure(
            "Action.TButton",
            padding=(12, 8),
            font=("Segoe UI", 10),
        )

    def _create_widgets(self):
        content = ttk.Frame(self, style="App.TFrame", padding=20)
        content.pack(fill="both", expand=True)
        content.columnconfigure(1, weight=1)
        ttk.Label(
            content,
            text="Categorize Images and Print Labels",
            style="Title.TLabel",
        ).grid(row=0, column=0, columnspan=3, sticky="w", pady=(0, 16))

        ttk.Label(content, text="Images folder", style="Section.TLabel").grid(
            row=1, column=0, sticky="w", padx=(0, 12), pady=5
        )
        ttk.Entry(content, textvariable=self.input_folder).grid(
            row=1, column=1, sticky="ew", pady=5
        )
        ttk.Button(
            content,
            text="Browse...",
            style="Action.TButton",
            command=self._browse_input,
        ).grid(row=1, column=2, padx=(8, 0), pady=5)

        ttk.Label(content, text="Output folder", style="Section.TLabel").grid(
            row=2, column=0, sticky="w", padx=(0, 12), pady=5
        )
        ttk.Entry(content, textvariable=self.output_folder).grid(
            row=2, column=1, sticky="ew", pady=5
        )
        ttk.Button(
            content,
            text="Browse...",
            style="Action.TButton",
            command=self._browse_output,
        ).grid(row=2, column=2, padx=(8, 0), pady=5)

        ttk.Label(content, text="Document format", style="Section.TLabel").grid(
            row=3, column=0, sticky="w", padx=(0, 12), pady=5
        )
        ttk.Combobox(
            content,
            textvariable=self.output_format,
            values=("PDF", "Word document", "Plain text"),
            state="readonly",
        ).grid(row=3, column=1, sticky="ew", pady=5)

        ttk.Label(
            content,
            text="Categories and objects",
            style="Section.TLabel",
        ).grid(row=4, column=0, columnspan=3, sticky="w", pady=(18, 4))
        ttk.Label(
            content,
            text=(
                "Objects are comma-separated names/keywords the detector should match.\n"
                "Supports common camera RAW files such as CR2, CR3, NEF, ARW, DNG, RAF, ORF, and RW2."
            ),
            style="Hint.TLabel",
        ).grid(row=5, column=0, columnspan=3, sticky="nw")

        category_panel = ttk.Frame(content, style="App.TFrame")
        category_panel.grid(row=6, column=0, columnspan=3, sticky="nsew", pady=8)
        category_panel.columnconfigure(0, weight=1)
        category_panel.columnconfigure(1, weight=2)
        category_panel.rowconfigure(0, weight=1)
        content.rowconfigure(6, weight=1)

        list_frame = ttk.Frame(category_panel, style="App.TFrame")
        list_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 12))
        list_frame.rowconfigure(0, weight=1)
        list_frame.columnconfigure(0, weight=1)
        self.category_list = tk.Listbox(
            list_frame,
            exportselection=False,
            height=8,
            activestyle="none",
        )
        self.category_list.grid(row=0, column=0, sticky="nsew")
        scrollbar = ttk.Scrollbar(
            list_frame,
            orient="vertical",
            command=self.category_list.yview,
        )
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.category_list.configure(yscrollcommand=scrollbar.set)
        self.category_list.bind("<<ListboxSelect>>", self._select_category)

        editor = ttk.Frame(category_panel, style="App.TFrame")
        editor.grid(row=0, column=1, sticky="new")
        editor.columnconfigure(0, weight=1)
        ttk.Label(editor, text="Category name", style="Section.TLabel").grid(
            row=0, column=0, sticky="w"
        )
        self.category_name = ttk.Entry(editor)
        self.category_name.grid(row=1, column=0, sticky="ew", pady=(3, 10))
        ttk.Label(editor, text="Objects / keywords", style="Section.TLabel").grid(
            row=2, column=0, sticky="w"
        )
        self.object_names = ttk.Entry(editor)
        self.object_names.grid(row=3, column=0, sticky="ew", pady=(3, 10))

        editor_buttons = ttk.Frame(editor, style="App.TFrame")
        editor_buttons.grid(row=4, column=0, sticky="ew")
        ttk.Button(
            editor_buttons,
            text="Add / Update",
            command=self._save_category,
        ).pack(side="left")
        ttk.Button(
            editor_buttons,
            text="Remove",
            command=self._remove_category,
        ).pack(side="left", padx=(8, 0))
        ttk.Button(
            editor_buttons,
            text="Clear",
            command=self._clear_category_fields,
        ).pack(side="left", padx=(8, 0))

        ttk.Label(
            content,
            text="Labels include the filename, category, detected object, and confidence.",
            style="Hint.TLabel",
        ).grid(row=7, column=0, columnspan=3, sticky="w", pady=(8, 10))
        self.status_label = ttk.Label(
            content,
            text="Ready",
            style="Hint.TLabel",
        )
        self.status_label.grid(row=8, column=0, columnspan=2, sticky="w")
        self.sort_button = ttk.Button(
            content,
            text="Export labels",
            style="Action.TButton",
            command=self._start_export,
        )
        self.sort_button.grid(row=8, column=2, sticky="e")

    def _browse_input(self):
        selected = filedialog.askdirectory(
            parent=self,
            title="Choose the folder containing images",
            initialdir=self.input_folder.get() or None,
        )
        if selected:
            self.input_folder.set(selected)

    def _browse_output(self):
        selected = filedialog.askdirectory(
            parent=self,
            title="Choose the folder for the label document",
            initialdir=self.output_folder.get() or None,
        )
        if selected:
            self.output_folder.set(selected)

    def _refresh_categories(self, selected_name=None):
        self.category_list.delete(0, tk.END)
        self.category_names = list(self.categories)
        for name in self.category_names:
            self.category_list.insert(tk.END, name)
        if selected_name in self.category_names:
            index = self.category_names.index(selected_name)
            self.category_list.selection_set(index)
            self.category_list.activate(index)

    def _select_category(self, event):
        selection = event.widget.curselection()
        if not selection:
            return
        name = self.category_names[selection[0]]
        self.category_name.delete(0, tk.END)
        self.category_name.insert(0, name)
        self.object_names.delete(0, tk.END)
        self.object_names.insert(0, ", ".join(self.categories[name]))

    def _save_category(self):
        name = self.category_name.get().strip()
        objects = [
            item.strip()
            for item in self.object_names.get().split(",")
            if item.strip()
        ]
        if not name or not objects:
            messagebox.showwarning(
                "Category required",
                "Enter a category name and at least one object or keyword.",
                parent=self,
            )
            return

        selected = self.category_list.curselection()
        previous_name = (
            self.category_names[selected[0]] if selected else None
        )
        duplicate = next(
            (
                existing
                for existing in self.categories
                if existing.casefold() == name.casefold()
                and existing != previous_name
            ),
            None,
        )
        if duplicate:
            messagebox.showwarning(
                "Duplicate category",
                f"A category named '{duplicate}' already exists.",
                parent=self,
            )
            return

        if previous_name is not None:
            del self.categories[previous_name]
        self.categories[name] = objects
        self._refresh_categories(name)

    def _remove_category(self):
        selection = self.category_list.curselection()
        if not selection:
            return
        name = self.category_names[selection[0]]
        del self.categories[name]
        self._refresh_categories()
        self._clear_category_fields()

    def _clear_category_fields(self):
        self.category_list.selection_clear(0, tk.END)
        self.category_name.delete(0, tk.END)
        self.object_names.delete(0, tk.END)

    def _start_export(self):
        source = self.input_folder.get().strip()
        destination = self.output_folder.get().strip()
        if not source or not destination:
            messagebox.showwarning(
                "Folders required",
                "Choose both an images folder and an output folder.",
                parent=self,
            )
            return

        if not self.categories:
            messagebox.showwarning(
                "Categories required",
                "Add at least one category with one or more objects.",
                parent=self,
            )
            return
        elif not Path(source).is_dir():
            messagebox.showwarning(
                "Invalid images folder",
                f"The images folder does not exist or is not a directory:\n{source}",
                parent=self,
            )
            return

        if not Path(destination).is_dir():
            if messagebox.askyesno(
                "Create output folder?",
                f"The output folder does not exist. Would you like to create it?\n{destination}",
                parent=self,
            ):
                try:
                    Path(destination).mkdir(parents=True, exist_ok=True)
                except OSError as error:
                    messagebox.showerror(
                        "Could not create output folder",
                        str(error),
                        parent=self,
                    )
                    return
            else:
                return

        format_info = {
            "PDF": (".pdf", "PDF document"),
            "Word document": (".docx", "Word document"),
            "Plain text": (".txt", "Text document"),
        }
        extension, filetype_label = format_info[self.output_format.get()]
        output_path = filedialog.asksaveasfilename(
            parent=self,
            title="Save label document",
            initialdir=destination,
            initialfile=f"image_labels{extension}",
            defaultextension=extension,
            filetypes=[(filetype_label, f"*{extension}")],
        )
        if not output_path:
            return
        if Path(output_path).suffix.lower() != extension:
            output_path = str(Path(output_path).with_suffix(extension))

        settings = {
            "input_folder": source,
            "output_folder": destination,
            "output_path": output_path,
            "format": extension[1:],
            "categories": {
                name: list(objects) for name, objects in self.categories.items()
            },
        }
        self._sorting = True
        self.sort_button.configure(state="disabled")
        self.status_label.configure(text="Analyzing images and exporting labels...")
        threading.Thread(
            target=self._export_worker,
            args=(settings,),
            daemon=True,
        ).start()

    def _export_worker(self, settings):
        try:
            results = self.on_export(settings)
        except Exception as error:
            self.after(0, self._export_failed, str(error))
        else:
            self.after(0, self._export_completed, len(results))

    def _export_failed(self, error):
        self._sorting = False
        self.sort_button.configure(state="normal")
        self.status_label.configure(text="Export failed")
        messagebox.showerror("Could not export labels", error, parent=self)

    def _export_completed(self, count):
        self._sorting = False
        self.sort_button.configure(state="normal")
        self.status_label.configure(text=f"Export complete - {count} image(s)")
        messagebox.showinfo(
            "Export complete",
            f"Label document created for {count} image(s).",
            parent=self,
        )


    def _close_window(self):
        if self._sorting:
            messagebox.showinfo(
                "Export in progress",
                "Please wait for the export to finish before closing this window.",
                parent=self,
            )
            return
        self.destroy()
        
class CategoryCustomizationDialog(tk.Toplevel):
    def __init__(self, parent, categories, on_apply):
        super().__init__(parent)
        self.title("Customize Categories")
        self.geometry("560x340")
        self.minsize(500, 300)
        self.transient(parent)
        self.protocol("WM_DELETE_WINDOW", self.destroy)

        self.categories = {
            name: list(keywords) for name, keywords in categories.items()
        }
        self.on_apply = on_apply
        self.category_names = []
        self._create_widgets()
        self._refresh_categories()
        self.grab_set()

    def _create_widgets(self):
        content = ttk.Frame(self, padding=16)
        content.pack(fill="both", expand=True)
        content.columnconfigure(0, weight=1)
        content.columnconfigure(1, weight=2)
        content.rowconfigure(1, weight=1)

        ttk.Label(
            content,
            text="Choose the category and keywords to match against model predictions.",
            wraplength=500,
        ).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 10))

        self.category_list = tk.Listbox(content, exportselection=False)
        self.category_list.grid(row=1, column=0, sticky="nsew", padx=(0, 12))
        self.category_list.bind("<<ListboxSelect>>", self._select_category)

        editor = ttk.Frame(content)
        editor.grid(row=1, column=1, sticky="new")
        editor.columnconfigure(0, weight=1)
        ttk.Label(editor, text="Category name").grid(row=0, column=0, sticky="w")
        self.category_name = ttk.Entry(editor)
        self.category_name.grid(row=1, column=0, sticky="ew", pady=(2, 8))
        ttk.Label(editor, text="Objects / keywords (comma-separated)").grid(
            row=2, column=0, sticky="w"
        )
        self.object_names = ttk.Entry(editor)
        self.object_names.grid(row=3, column=0, sticky="ew", pady=(2, 8))

        edit_buttons = ttk.Frame(editor)
        edit_buttons.grid(row=4, column=0, sticky="w")
        ttk.Button(
            edit_buttons,
            text="Add / Update",
            command=self._save_category,
        ).pack(side="left")
        ttk.Button(
            edit_buttons,
            text="Remove",
            command=self._remove_category,
        ).pack(side="left", padx=(6, 0))
        ttk.Button(
            edit_buttons,
            text="Clear",
            command=self._clear_fields,
        ).pack(side="left", padx=(6, 0))

        footer = ttk.Frame(content)
        footer.grid(row=2, column=0, columnspan=2, sticky="e", pady=(12, 0))
        ttk.Button(footer, text="Cancel", command=self.destroy).pack(side="right")
        ttk.Button(footer, text="Apply", command=self._apply).pack(
            side="right",
            padx=(0, 8),
        )

    def _refresh_categories(self, selected_name=None):
        self.category_list.delete(0, tk.END)
        self.category_names = list(self.categories)
        for name in self.category_names:
            self.category_list.insert(tk.END, name)
        if selected_name in self.category_names:
            index = self.category_names.index(selected_name)
            self.category_list.selection_set(index)
            self.category_list.activate(index)

    def _select_category(self, event):
        selection = event.widget.curselection()
        if not selection:
            return
        name = self.category_names[selection[0]]
        self.category_name.delete(0, tk.END)
        self.category_name.insert(0, name)
        self.object_names.delete(0, tk.END)
        self.object_names.insert(0, ", ".join(self.categories[name]))

    def _save_category(self):
        name = self.category_name.get().strip()
        keywords = [
            keyword.strip()
            for keyword in self.object_names.get().split(",")
            if keyword.strip()
        ]
        if not name or not keywords:
            messagebox.showwarning(
                "Category required",
                "Enter a category name and at least one keyword.",
                parent=self,
            )
            return

        selection = self.category_list.curselection()
        previous_name = (
            self.category_names[selection[0]] if selection else None
        )
        duplicate = next(
            (
                existing
                for existing in self.categories
                if existing.casefold() == name.casefold()
                and existing != previous_name
            ),
            None,
        )
        if duplicate:
            messagebox.showwarning(
                "Duplicate category",
                f"A category named '{duplicate}' already exists.",
                parent=self,
            )
            return

        if previous_name is not None:
            del self.categories[previous_name]
        self.categories[name] = keywords
        self._refresh_categories(name)

    def _remove_category(self):
        selection = self.category_list.curselection()
        if not selection:
            return
        del self.categories[self.category_names[selection[0]]]
        self._refresh_categories()
        self._clear_fields()

    def _clear_fields(self):
        self.category_list.selection_clear(0, tk.END)
        self.category_name.delete(0, tk.END)
        self.object_names.delete(0, tk.END)

    def _apply(self):
        if not self.categories:
            messagebox.showwarning(
                "Categories required",
                "Keep at least one category with one or more keywords.",
                parent=self,
            )
            return
        self.on_apply(self.categories)
        self.destroy()


class ReadOnlyTextDialog(simpledialog.Dialog):

    def __init__(self, parent, title=None, text=""):
        self.text = text
        super().__init__(parent, title=title)

    def body(self, master):
        # Create a scrollable multiline text widget
        self.textbox = ScrolledText(
            master, wrap=tk.WORD, font=("Consolas", 10)
        )
        self.textbox.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

        # Insert the text before disabling the widget
        self.textbox.insert("1.0", self.text)

        # Make the textbox read-only
        self.textbox.configure(state="disabled")

        return self.textbox  # Initial focus
    
    def export_to_report(self):
        # Export the text to a report file
        report_path = filedialog.asksaveasfilename(
            parent=self,
            title="Save Report",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
        )
        if report_path:
            try:
                with open(report_path, "w", encoding="utf-8") as f:
                    f.write(self.text)
                messagebox.showinfo(
                    "Export Successful",
                    f"Report exported successfully to:\n{report_path}",
                    parent=self,
                )
            except Exception as e:
                messagebox.showerror(
                    "Export Failed",
                    f"Failed to export report:\n{e}",
                    parent=self,
                )

    def buttonbox(self):
        # Override to show only an "OK" button instead of "OK" and "Cancel"
        box = tk.Frame(self)

        export_btn = tk.Button(
            box, text="Export to report", width=12, command=self.export_to_report
        )
        export_btn.pack(pady=5)

        ok_btn = tk.Button(
            box, text="OK", width=10, command=self.ok, default=tk.ACTIVE
        )
        ok_btn.pack(pady=5)

        self.bind("<Return>", self.ok)
        self.bind("<Escape>", self.ok)

        box.pack()

class CategorizeSingle(tk.Toplevel):
    def __init__(
        self,
        parent,
        on_categorize,
        categories,
    ):
        super().__init__(parent)

        self.title("Categorize a Single Image File")
        self.geometry("760x440")
        self.minsize(680, 400)
        self.transient(parent)
        self.protocol("WM_DELETE_WINDOW", self._close_window)

        self.on_categorize = on_categorize
        self._categorizing = False
        self.categories = {
            name: list(objects) for name, objects in categories.items()
        }
        self.image_file = tk.StringVar(value="")

        self._configure_style()
        self._create_widgets()
        
    def _configure_style(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure(".", background="#f4f6f8", foreground="#20242a")
        style.configure("App.TFrame", background="#f4f6f8")
        style.configure(
            "Title.TLabel",
            background="#f4f6f8",
            foreground="#1f2933",
            font=("Segoe UI", 20, "bold"),
        )
        style.configure(
            "Section.TLabel",
            background="#f4f6f8",
            foreground="#20242a",
            font=("Segoe UI", 11, "bold"),
        )
        style.configure(
            "Hint.TLabel",
            background="#f4f6f8",
            foreground="#52606d",
            font=("Segoe UI", 9),
        )
        style.configure(
            "Action.TButton",
            padding=(12, 8),
            font=("Segoe UI", 10),
        )
        
    def _create_widgets(self):
        content = ttk.Frame(self, style="App.TFrame", padding=24)
        content.pack(fill="both", expand=True)
        content.columnconfigure(0, weight=1)

        ttk.Label(
            content,
            text="Categorize a Single Image",
            style="Title.TLabel",
        ).grid(row=0, column=0, sticky="w")
        ttk.Label(
            content,
            text="Choose an image file, or click a demo thumbnail to preview it.",
            style="Hint.TLabel",
        ).grid(row=1, column=0, sticky="w", pady=(2, 14))

        file_row = ttk.Frame(content, style="App.TFrame")
        file_row.grid(row=2, column=0, sticky="ew")
        file_row.columnconfigure(0, weight=1)
        self.image_entry = ttk.Entry(
            file_row, textvariable=self.image_file, state="readonly"
        )
        self.image_entry.grid(row=0, column=0, sticky="ew", padx=(0, 8))

        ttk.Button(
            file_row,
            text="Browse...",
            style="Action.TButton",
            command=self._browse_image,
        ).grid(row=0, column=1)

        ttk.Label(
            content,
            text="Demo images",
            style="Section.TLabel",
        ).grid(row=3, column=0, sticky="w", pady=(18, 8))
        demos = ttk.Frame(content, style="App.TFrame")
        demos.grid(row=4, column=0, sticky="ew")
        for column in range(4):
            demos.columnconfigure(column, weight=1)

        self._demo_photos = []
        self.demo_buttons = []
        test_images = TestImages()
        demo_specs = (
            ("Cat", test_images.img1),
            ("Rose", test_images.img2),
            ("Bird", test_images.img3),
            ("Turtle", test_images.img4),
        )
        for index, (name, image_path) in enumerate(demo_specs):
            with Image.open(image_path) as source:
                thumbnail = ImageOps.fit(source, (120, 72), method=Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(thumbnail)
            self._demo_photos.append(photo)

            button = tk.Button(
                demos,
                image=photo,
                text=name,
                compound="top",
                command=lambda title=name, path=str(image_path): self._select_demo(
                    title,
                    path,
                ),
                cursor="hand2",
                relief="raised",
                bd=1,
                padx=6,
                pady=6,
                background="#ffffff",
                activebackground="#edf3f8",
                font=("Segoe UI", 9),
            )
            button.grid(
                row=0,
                column=index,
                sticky="ew",
                padx=(0 if index == 0 else 6, 0),
            )
            self.demo_buttons.append(button)

        self.status_label = ttk.Label(
            content,
            text="Select an image file to begin.",
            style="Hint.TLabel",
        )
        self.status_label.grid(row=5, column=0, sticky="w", pady=(14, 8))
        self.categorize_button = ttk.Button(
            content,
            text="Categorize image",
            style="Action.TButton",
            state="disabled",
            command=self._categorize_image,
        )
        self.categorize_button.grid(row=6, column=0, sticky="e")
        self.customize_button = ttk.Button(
            content,
            text="Customize categories...",
            style="Action.TButton",
            command=self._customize_categories,
        )
        self.customize_button.grid(row=6, column=0, sticky="w")

    def _customize_categories(self):
        CategoryCustomizationDialog(
            self,
            self.categories,
            self._set_categories,
        )

    def _set_categories(self, categories):
        self.categories = {
            name: list(keywords) for name, keywords in categories.items()
        }
        self.status_label.configure(text="Custom categories ready.")

    def _browse_image(self):
        selected = filedialog.askopenfilename(
            parent=self,
            title="Choose an image to categorize",
            filetypes=[
                (
                    "Image files",
                    "*.jpg *.jpeg *.png *.bmp *.gif *.tif *.tiff *.webp "
                    "*.cr2 *.cr3 *.nef *.arw *.dng *.raf *.orf *.rw2",
                ),
                ("All files", "*.*"),
            ],
        )
        if selected:
            self.image_file.set(selected)
            self.status_label.configure(text="Image selected and ready to categorize.")
            self.categorize_button.configure(state="normal")
            for button in self.demo_buttons:
                button.configure(relief="raised", bd=1)

    def _select_demo(self, title, image_path):
        self.image_file.set(image_path)
        self.categorize_button.configure(state="normal")
        self.status_label.configure(
            text=f"{title} demo selected and ready to categorize."
        )
        for button in self.demo_buttons:
            button.configure(relief="sunken" if button.cget("text") == title else "raised")

    def _categorize_image(self):
        image_file = self.image_file.get().strip()
        if not image_file:
            messagebox.showwarning(
                "Image required",
                "Choose an image file before categorizing.",
                parent=self,
            )
            return
        settings = {
            "image_file": image_file,
            "categories": {
                name: list(objects) for name, objects in self.categories.items()
            },
        }
        self._categorizing = True
        self.categorize_button.configure(state="disabled")
        self.customize_button.configure(state="disabled")
        self.status_label.configure(text="Categorizing image...")
        threading.Thread(
            target=self._categorize_worker,
            args=(settings,),
            daemon=True,
        ).start()

    def _categorize_worker(self, settings):
        try:
            result = self.on_categorize(settings)
        except Exception as error:
            self.after(0, self._categorize_failed, str(error))
        else:
            self.after(0, self._categorize_completed, result)

    def _categorize_failed(self, error):
        self._categorizing = False
        self.categorize_button.configure(state="normal")
        self.customize_button.configure(state="normal")
        self.status_label.configure(text="Categorization failed")
        messagebox.showerror(
            "Could not categorize image",
            error,
            parent=self,
        )

    def _categorize_completed(self, result):
        self._categorizing = False
        self.categorize_button.configure(state="normal")
        self.customize_button.configure(state="normal")
        self.status_label.configure(text="Categorization complete")
        if result is not None:
            ReadOnlyTextDialog(
                self,
                title="Categorization Result",
                text=result,
            )

    def _close_window(self):
        if self._categorizing:
            messagebox.showinfo(
                "Categorization in progress",
                "Please wait for categorization to finish before closing this window.",
                parent=self,
            )
            return
        self.destroy()
