"""
PyOS GUI Launcher - Graphical User Interface for PyOS
Uses tkinter for a modern GUI experience

Note: For Windows-like interface, use gui/windows_os.py instead
"""
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import threading
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from kernel.kernel import Kernel, Priority
from filesystem.fs import FileSystem
from apps.text_editor import TextEditor
from apps.calculator import Calculator
from apps.file_manager import FileManager
from apps.terminal import Terminal
from browser.browser import Browser

class PyOSGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("PyOS - Python Operating System")
        self.root.geometry("1000x700")
        self.root.configure(bg='#2b2b2b')
        
        # Initialize OS components
        self.kernel = Kernel()
        self.filesystem = FileSystem()
        self.current_app = None
        self.app_window = None
        
        # Style configuration
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TButton', padding=10, font=('Segoe UI', 10))
        style.configure('TLabel', background='#2b2b2b', foreground='#ffffff', font=('Segoe UI', 10))
        
        self.create_main_interface()
    
    def create_main_interface(self):
        """Create main GUI interface"""
        # Main container
        main_frame = tk.Frame(self.root, bg='#2b2b2b')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Header
        header_frame = tk.Frame(main_frame, bg='#1e1e1e', relief=tk.RAISED, bd=2)
        header_frame.pack(fill=tk.X, pady=(0, 10))
        
        title_label = tk.Label(
            header_frame,
            text="PyOS - Python Operating System",
            bg='#1e1e1e',
            fg='#00ff00',
            font=('Segoe UI', 16, 'bold'),
            pady=10
        )
        title_label.pack()
        
        # Application buttons frame
        apps_frame = tk.LabelFrame(
            main_frame,
            text="Applications",
            bg='#2b2b2b',
            fg='#ffffff',
            font=('Segoe UI', 12, 'bold'),
            padx=10,
            pady=10
        )
        apps_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Create application buttons in a grid
        buttons_frame = tk.Frame(apps_frame, bg='#2b2b2b')
        buttons_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        apps = [
            ("Web Browser", "🌐", self.launch_browser, 0, 0),
            ("Text Editor", "📝", self.launch_editor, 0, 1),
            ("Calculator", "🔢", self.launch_calculator, 0, 2),
            ("File Manager", "📁", self.launch_file_manager, 1, 0),
            ("Terminal", "💻", self.launch_terminal, 1, 1),
            ("System Info", "ℹ️", self.show_system_info, 1, 2),
        ]
        
        for app_name, icon, command, row, col in apps:
            btn = tk.Button(
                buttons_frame,
                text=f"{icon}\n{app_name}",
                command=command,
                bg='#3c3c3c',
                fg='#ffffff',
                font=('Segoe UI', 11),
                width=15,
                height=4,
                relief=tk.RAISED,
                bd=2,
                cursor='hand2',
                activebackground='#4c4c4c',
                activeforeground='#00ff00'
            )
            btn.grid(row=row, column=col, padx=10, pady=10, sticky='nsew')
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg='#4c4c4c'))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg='#3c3c3c'))
        
        # Configure grid weights
        for i in range(3):
            buttons_frame.columnconfigure(i, weight=1)
        for i in range(2):
            buttons_frame.rowconfigure(i, weight=1)
        
        # Status bar
        status_frame = tk.Frame(main_frame, bg='#1e1e1e', relief=tk.SUNKEN, bd=1)
        status_frame.pack(fill=tk.X)
        
        self.status_label = tk.Label(
            status_frame,
            text="Ready | PyOS v1.0",
            bg='#1e1e1e',
            fg='#00ff00',
            font=('Segoe UI', 9),
            anchor='w',
            padx=10,
            pady=5
        )
        self.status_label.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        # System info label
        sys_info = self.kernel.get_system_info()
        sys_label = tk.Label(
            status_frame,
            text=f"Processes: {sys_info['total_processes']} | Memory: {sys_info['free_memory'] // (1024**2)} MB free",
            bg='#1e1e1e',
            fg='#ffffff',
            font=('Segoe UI', 9),
            padx=10
        )
        sys_label.pack(side=tk.RIGHT)
        
        # Menu bar
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        file_menu = tk.Menu(menubar, tearoff=0, bg='#2b2b2b', fg='#ffffff')
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        apps_menu = tk.Menu(menubar, tearoff=0, bg='#2b2b2b', fg='#ffffff')
        menubar.add_cascade(label="Applications", menu=apps_menu)
        apps_menu.add_command(label="Browser", command=self.launch_browser)
        apps_menu.add_command(label="Text Editor", command=self.launch_editor)
        apps_menu.add_command(label="Calculator", command=self.launch_calculator)
        apps_menu.add_command(label="File Manager", command=self.launch_file_manager)
        apps_menu.add_command(label="Terminal", command=self.launch_terminal)
        
        help_menu = tk.Menu(menubar, tearoff=0, bg='#2b2b2b', fg='#ffffff')
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self.show_about)
        help_menu.add_command(label="System Info", command=self.show_system_info)
    
    def update_status(self, message: str):
        """Update status bar"""
        self.status_label.config(text=message)
        self.root.update_idletasks()
    
    def launch_browser(self):
        """Launch web browser"""
        self.update_status("Launching Browser...")
        browser_window = tk.Toplevel(self.root)
        browser_window.title("PyOS Browser")
        browser_window.geometry("900x600")
        browser_window.configure(bg='#2b2b2b')
        
        # Address bar frame
        addr_frame = tk.Frame(browser_window, bg='#1e1e1e', pady=5)
        addr_frame.pack(fill=tk.X, padx=5, pady=5)
        
        tk.Label(addr_frame, text="URL:", bg='#1e1e1e', fg='#ffffff', font=('Segoe UI', 10)).pack(side=tk.LEFT, padx=5)
        url_entry = tk.Entry(addr_frame, font=('Segoe UI', 10), width=60)
        url_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        
        browser = Browser()
        
        def navigate():
            url = url_entry.get()
            if url:
                browser.navigate_to(url)
                update_display()
        
        nav_btn = tk.Button(addr_frame, text="Go", command=navigate, bg='#3c3c3c', fg='#ffffff', font=('Segoe UI', 10))
        nav_btn.pack(side=tk.LEFT, padx=5)
        
        # Content area
        content_text = scrolledtext.ScrolledText(
            browser_window,
            bg='#ffffff',
            fg='#000000',
            font=('Courier', 10),
            wrap=tk.WORD
        )
        content_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        def update_display():
            content_text.delete(1.0, tk.END)
            content = browser.render_display()
            content_text.insert(tk.END, '\n'.join(content))
            self.update_status(f"Browser: {browser.engine.get_title()}")
        
        browser.start()
        update_display()
        
        url_entry.bind('<Return>', lambda e: navigate())
        self.update_status("Browser ready")
    
    def launch_editor(self):
        """Launch text editor"""
        self.update_status("Launching Text Editor...")
        editor_window = tk.Toplevel(self.root)
        editor_window.title("PyOS Text Editor")
        editor_window.geometry("800x600")
        editor_window.configure(bg='#2b2b2b')
        
        editor = TextEditor()
        
        # Menu frame
        menu_frame = tk.Frame(editor_window, bg='#1e1e1e', pady=5)
        menu_frame.pack(fill=tk.X, padx=5, pady=5)
        
        def open_file():
            filename = filedialog.askopenfilename()
            if filename:
                if editor.open_file(filename):
                    update_display()
                    self.update_status(f"Opened: {filename}")
        
        def save_file():
            filename = filedialog.asksaveasfilename()
            if filename:
                if editor.save_file(filename):
                    self.update_status(f"Saved: {filename}")
        
        tk.Button(menu_frame, text="Open", command=open_file, bg='#3c3c3c', fg='#ffffff', font=('Segoe UI', 9)).pack(side=tk.LEFT, padx=2)
        tk.Button(menu_frame, text="Save", command=save_file, bg='#3c3c3c', fg='#ffffff', font=('Segoe UI', 9)).pack(side=tk.LEFT, padx=2)
        tk.Button(menu_frame, text="New", command=lambda: [editor.new_file(), update_display()], bg='#3c3c3c', fg='#ffffff', font=('Segoe UI', 9)).pack(side=tk.LEFT, padx=2)
        
        # Text area
        text_area = scrolledtext.ScrolledText(
            editor_window,
            bg='#ffffff',
            fg='#000000',
            font=('Courier', 11),
            wrap=tk.NONE
        )
        text_area.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        def update_display():
            text_area.delete(1.0, tk.END)
            text = '\n'.join(editor.get_content())
            text_area.insert(tk.END, text)
        
        def on_text_change(event=None):
            content = text_area.get(1.0, tk.END + '-1c').splitlines()
            editor.lines = content if content else [""]
        
        text_area.bind('<KeyRelease>', on_text_change)
        update_display()
        self.update_status("Text Editor ready")
    
    def launch_calculator(self):
        """Launch calculator"""
        self.update_status("Launching Calculator...")
        calc_window = tk.Toplevel(self.root)
        calc_window.title("PyOS Calculator")
        calc_window.geometry("400x500")
        calc_window.configure(bg='#2b2b2b')
        
        calc = Calculator()
        
        # Display
        display_frame = tk.Frame(calc_window, bg='#1e1e1e', pady=10)
        display_frame.pack(fill=tk.X, padx=10, pady=10)
        
        display_var = tk.StringVar(value="0")
        display_label = tk.Label(
            display_frame,
            textvariable=display_var,
            bg='#1e1e1e',
            fg='#00ff00',
            font=('Courier', 20, 'bold'),
            anchor='e',
            padx=10
        )
        display_label.pack(fill=tk.X)
        
        # Button frame
        button_frame = tk.Frame(calc_window, bg='#2b2b2b')
        button_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        buttons = [
            ['C', 'CE', '⌫', '/'],
            ['7', '8', '9', '*'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['0', '.', '=', '=']
        ]
        
        def button_click(char):
            if char == 'C':
                calc.clear()
            elif char == 'CE':
                calc.clear_entry()
            elif char == '⌫':
                calc.backspace()
            elif char == '=':
                calc.evaluate()
            else:
                calc.input_char(char)
            display_var.set(calc.get_display())
        
        for i, row in enumerate(buttons):
            for j, btn_text in enumerate(row):
                if btn_text == '=' and i == 4:
                    btn = tk.Button(
                        button_frame,
                        text=btn_text,
                        command=lambda c=btn_text: button_click(c),
                        bg='#ff6600',
                        fg='#ffffff',
                        font=('Segoe UI', 14, 'bold'),
                        width=6,
                        height=2
                    )
                    btn.grid(row=i, column=j, padx=2, pady=2, columnspan=2, sticky='nsew')
                else:
                    bg_color = '#4c4c4c' if btn_text in ['/', '*', '-', '+'] else '#3c3c3c'
                    btn = tk.Button(
                        button_frame,
                        text=btn_text,
                        command=lambda c=btn_text: button_click(c),
                        bg=bg_color,
                        fg='#ffffff',
                        font=('Segoe UI', 14, 'bold'),
                        width=6,
                        height=2
                    )
                    btn.grid(row=i, column=j, padx=2, pady=2, sticky='nsew')
        
        for i in range(4):
            button_frame.columnconfigure(i, weight=1)
        for i in range(5):
            button_frame.rowconfigure(i, weight=1)
        
        self.update_status("Calculator ready")
    
    def launch_file_manager(self):
        """Launch file manager"""
        self.update_status("Launching File Manager...")
        fm_window = tk.Toplevel(self.root)
        fm_window.title("PyOS File Manager")
        fm_window.geometry("700x500")
        fm_window.configure(bg='#2b2b2b')
        
        fm = FileManager()
        
        # Path frame
        path_frame = tk.Frame(fm_window, bg='#1e1e1e', pady=5)
        path_frame.pack(fill=tk.X, padx=5, pady=5)
        
        path_label = tk.Label(path_frame, text="Path:", bg='#1e1e1e', fg='#ffffff', font=('Segoe UI', 10))
        path_label.pack(side=tk.LEFT, padx=5)
        path_entry = tk.Entry(path_frame, font=('Segoe UI', 10), width=50)
        path_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        path_entry.insert(0, fm.get_current_path())
        
        # File list
        list_frame = tk.Frame(fm_window, bg='#2b2b2b')
        list_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        listbox = tk.Listbox(list_frame, bg='#ffffff', fg='#000000', font=('Courier', 10))
        listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        scrollbar = tk.Scrollbar(list_frame, orient=tk.VERTICAL, command=listbox.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        listbox.config(yscrollcommand=scrollbar.set)
        
        def update_list():
            listbox.delete(0, tk.END)
            files = fm.list_files()
            for file_info in files:
                icon = "[DIR]" if file_info['is_dir'] else "[FILE]"
                size = fm.format_size(file_info['size']) if not file_info['is_dir'] else ""
                listbox.insert(tk.END, f"{icon} {file_info['name']} {size}")
        
        update_list()
        
        def on_double_click(event):
            selection = listbox.curselection()
            if selection:
                index = selection[0]
                files = fm.list_files()
                if index < len(files):
                    file_info = files[index]
                    if file_info['is_dir']:
                        fm.change_directory(file_info['name'])
                        path_entry.delete(0, tk.END)
                        path_entry.insert(0, fm.get_current_path())
                        update_list()
        
        listbox.bind('<Double-Button-1>', on_double_click)
        self.update_status("File Manager ready")
    
    def launch_terminal(self):
        """Launch terminal"""
        self.update_status("Launching Terminal...")
        term_window = tk.Toplevel(self.root)
        term_window.title("PyOS Terminal")
        term_window.geometry("800x500")
        term_window.configure(bg='#000000')
        
        terminal = Terminal()
        
        # Terminal output
        output_text = scrolledtext.ScrolledText(
            term_window,
            bg='#000000',
            fg='#00ff00',
            font=('Courier', 11),
            wrap=tk.WORD,
            insertbackground='#00ff00'
        )
        output_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Command entry
        entry_frame = tk.Frame(term_window, bg='#000000')
        entry_frame.pack(fill=tk.X, padx=5, pady=5)
        
        prompt_label = tk.Label(entry_frame, text=terminal.get_prompt(), bg='#000000', fg='#00ff00', font=('Courier', 11))
        prompt_label.pack(side=tk.LEFT)
        
        command_entry = tk.Entry(entry_frame, bg='#1a1a1a', fg='#00ff00', font=('Courier', 11), insertbackground='#00ff00')
        command_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        
        def execute_command(event=None):
            command = command_entry.get()
            if command:
                output = terminal.execute_command(command)
                terminal.add_output([command] + output)
                output_text.insert(tk.END, f"{terminal.get_prompt()}{command}\n")
                for line in output:
                    output_text.insert(tk.END, f"{line}\n")
                output_text.insert(tk.END, "\n")
                output_text.see(tk.END)
                command_entry.delete(0, tk.END)
                prompt_label.config(text=terminal.get_prompt())
        
        command_entry.bind('<Return>', execute_command)
        command_entry.focus()
        
        output_text.insert(tk.END, "PyOS Terminal - Type 'help' for commands\n\n")
        self.update_status("Terminal ready")
    
    def show_system_info(self):
        """Show system information"""
        info_window = tk.Toplevel(self.root)
        info_window.title("PyOS System Information")
        info_window.geometry("600x400")
        info_window.configure(bg='#2b2b2b')
        
        info_text = scrolledtext.ScrolledText(
            info_window,
            bg='#1e1e1e',
            fg='#00ff00',
            font=('Courier', 10),
            wrap=tk.WORD
        )
        info_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        sys_info = self.kernel.get_system_info()
        info = f"""PyOS System Information
{'=' * 50}

Memory:
  Total: {sys_info['total_memory'] / (1024**3):.2f} GB
  Free: {sys_info['free_memory'] / (1024**3):.2f} GB
  Used: {sys_info['used_memory'] / (1024**3):.2f} GB

Processes:
  Total: {sys_info['total_processes']}
  Running: {sys_info['running_processes']}
  Ready: {sys_info['ready_processes']}
  Blocked: {sys_info['blocked_processes']}

Uptime: {sys_info['uptime']:.2f} seconds
"""
        info_text.insert(tk.END, info)
        info_text.config(state=tk.DISABLED)
    
    def show_about(self):
        """Show about dialog"""
        about_text = """PyOS - Python Operating System
Version 1.0

A comprehensive operating system implementation in Python.

Features:
- Kernel with process and memory management
- Virtual file system
- Window manager
- Web browser
- Text editor, calculator, file manager, terminal
- 30,000+ system utility functions

Created for educational purposes.
"""
        messagebox.showinfo("About PyOS", about_text)

def main():
    """Launch PyOS GUI"""
    root = tk.Tk()
    app = PyOSGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()

