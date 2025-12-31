"""
PyOS Windows-like Interface - Full Windows-style desktop environment
"""
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading
import sys
import os
from typing import Dict, List, Optional

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from kernel.kernel import Kernel, Priority
from filesystem.fs import FileSystem
from apps.text_editor import TextEditor
from apps.calculator import Calculator
from apps.file_manager import FileManager
from apps.terminal import Terminal
from browser.browser import Browser

class WindowsOS:
    def __init__(self, root):
        self.root = root
        self.root.title("PyOS")
        self.root.attributes('-fullscreen', False)
        self.root.state('zoomed')  # Maximize on Windows
        self.root.configure(bg='#008080')  # Windows 95 teal background
        
        # Initialize OS components
        self.kernel = Kernel()
        self.filesystem = FileSystem()
        
        # Window management
        self.windows: Dict[int, tk.Toplevel] = {}
        self.window_counter = 0
        self.taskbar_buttons: Dict[int, tk.Button] = {}
        self.active_window_id: Optional[int] = None
        
        # Desktop icons
        self.desktop_icons = []
        
        self.create_desktop()
        self.create_taskbar()
        self.create_start_menu()
        
        # Bind events
        self.root.bind('<Button-1>', self.close_start_menu)
        
    def create_desktop(self):
        """Create Windows-like desktop"""
        self.desktop = tk.Frame(self.root, bg='#008080', cursor='arrow')
        self.desktop.pack(fill=tk.BOTH, expand=True)
        
        # Desktop icons
        icons_frame = tk.Frame(self.desktop, bg='#008080')
        icons_frame.pack(anchor='nw', padx=10, pady=10)
        
        desktop_items = [
            ("My Computer", "🖥️", self.open_my_computer),
            ("Recycle Bin", "🗑️", self.open_recycle_bin),
            ("Browser", "🌐", self.launch_browser),
            ("Text Editor", "📝", self.launch_editor),
            ("Calculator", "🔢", self.launch_calculator),
            ("File Manager", "📁", self.launch_file_manager),
            ("Terminal", "💻", self.launch_terminal),
        ]
        
        for i, (name, icon, command) in enumerate(desktop_items):
            icon_frame = tk.Frame(icons_frame, bg='#008080')
            icon_frame.grid(row=i//4, column=i%4, padx=15, pady=15, sticky='n')
            
            icon_label = tk.Label(
                icon_frame,
                text=icon,
                bg='#008080',
                font=('Segoe UI', 32),
                cursor='hand2'
            )
            icon_label.pack()
            icon_label.bind('<Button-1>', lambda e, cmd=command: cmd())
            
            name_label = tk.Label(
                icon_frame,
                text=name,
                bg='#008080',
                fg='#ffffff',
                font=('Segoe UI', 9),
                cursor='hand2'
            )
            name_label.pack()
            name_label.bind('<Button-1>', lambda e, cmd=command: cmd())
            
            self.desktop_icons.append((icon_frame, icon_label, name_label))
    
    def create_taskbar(self):
        """Create Windows-like taskbar"""
        self.taskbar = tk.Frame(self.root, bg='#C0C0C0', relief=tk.RAISED, bd=2, height=40)
        self.taskbar.pack(side=tk.BOTTOM, fill=tk.X)
        self.taskbar.pack_propagate(False)
        
        # Start button
        self.start_button = tk.Button(
            self.taskbar,
            text="Start",
            bg='#C0C0C0',
            font=('MS Sans Serif', 9, 'bold'),
            relief=tk.RAISED,
            bd=2,
            padx=10,
            pady=5,
            cursor='hand2',
            command=self.toggle_start_menu
        )
        self.start_button.pack(side=tk.LEFT, padx=2)
        
        # Taskbar buttons frame (for window buttons)
        self.taskbar_buttons_frame = tk.Frame(self.taskbar, bg='#C0C0C0')
        self.taskbar_buttons_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # System tray
        self.system_tray = tk.Frame(self.taskbar, bg='#C0C0C0')
        self.system_tray.pack(side=tk.RIGHT, padx=5)
        
        # Time label
        import datetime
        self.time_label = tk.Label(
            self.system_tray,
            text=datetime.datetime.now().strftime("%H:%M"),
            bg='#C0C0C0',
            font=('MS Sans Serif', 9),
            padx=5
        )
        self.time_label.pack(side=tk.RIGHT, padx=2)
        
        # Update time
        self.update_time()
    
    def create_start_menu(self):
        """Create Windows Start Menu"""
        self.start_menu = tk.Toplevel(self.root)
        self.start_menu.overrideredirect(True)
        self.start_menu.configure(bg='#C0C0C0', relief=tk.RAISED, bd=2)
        self.start_menu.withdraw()
        
        # Start menu frame
        menu_frame = tk.Frame(self.start_menu, bg='#C0C0C0')
        menu_frame.pack(fill=tk.BOTH, expand=True)
        
        # Header
        header = tk.Label(
            menu_frame,
            text="PyOS",
            bg='#000080',
            fg='#ffffff',
            font=('MS Sans Serif', 10, 'bold'),
            anchor='w',
            padx=10,
            pady=5
        )
        header.pack(fill=tk.X)
        
        # Programs menu
        programs_label = tk.Label(
            menu_frame,
            text="Programs",
            bg='#C0C0C0',
            font=('MS Sans Serif', 9, 'bold'),
            anchor='w',
            padx=20,
            pady=2
        )
        programs_label.pack(fill=tk.X)
        
        menu_items = [
            ("Browser", self.launch_browser),
            ("Text Editor", self.launch_editor),
            ("Calculator", self.launch_calculator),
            ("File Manager", self.launch_file_manager),
            ("Terminal", self.launch_terminal),
            ("System Info", self.show_system_info),
        ]
        
        for name, command in menu_items:
            item = tk.Label(
                menu_frame,
                text=f"  {name}",
                bg='#C0C0C0',
                font=('MS Sans Serif', 9),
                anchor='w',
                padx=30,
                pady=3,
                cursor='hand2'
            )
            item.pack(fill=tk.X)
            item.bind('<Button-1>', lambda e, cmd=command: [cmd(), self.close_start_menu()])
            item.bind('<Enter>', lambda e, w=item: w.config(bg='#000080', fg='#ffffff'))
            item.bind('<Leave>', lambda e, w=item: w.config(bg='#C0C0C0', fg='#000000'))
        
        # Separator
        separator = tk.Frame(menu_frame, bg='#808080', height=1)
        separator.pack(fill=tk.X, padx=10, pady=2)
        
        # Shutdown
        shutdown = tk.Label(
            menu_frame,
            text="  Shut Down...",
            bg='#C0C0C0',
            font=('MS Sans Serif', 9),
            anchor='w',
            padx=30,
            pady=3,
            cursor='hand2'
        )
        shutdown.pack(fill=tk.X)
        shutdown.bind('<Button-1>', lambda e: [self.shutdown(), self.close_start_menu()])
        shutdown.bind('<Enter>', lambda e, w=shutdown: w.config(bg='#000080', fg='#ffffff'))
        shutdown.bind('<Leave>', lambda e, w=shutdown: w.config(bg='#C0C0C0', fg='#000000'))
        
        self.start_menu_open = False
    
    def toggle_start_menu(self):
        """Toggle Start menu visibility"""
        if self.start_menu_open:
            self.close_start_menu()
        else:
            self.open_start_menu()
    
    def open_start_menu(self):
        """Show Start menu"""
        # Position menu above taskbar
        self.start_menu.deiconify()
        self.start_menu.update_idletasks()
        x = 2
        y = self.root.winfo_height() - self.taskbar.winfo_height() - self.start_menu.winfo_height()
        self.start_menu.geometry(f'+{x}+{y}')
        self.start_menu.lift()
        self.start_menu_open = True
    
    def close_start_menu(self, event=None):
        """Hide Start menu"""
        self.start_menu.withdraw()
        self.start_menu_open = False
    
    def update_time(self):
        """Update clock"""
        import datetime
        self.time_label.config(text=datetime.datetime.now().strftime("%H:%M"))
        self.root.after(60000, self.update_time)  # Update every minute
    
    def create_window(self, title: str, width: int = 600, height: int = 400) -> int:
        """Create a Windows-like window"""
        window_id = self.window_counter
        self.window_counter += 1
        
        window = tk.Toplevel(self.root)
        window.title(title)
        window.geometry(f"{width}x{height}")
        window.configure(bg='#C0C0C0')
        
        # Title bar
        title_bar = tk.Frame(window, bg='#000080', height=20, relief=tk.RAISED, bd=1)
        title_bar.pack(fill=tk.X)
        title_bar.pack_propagate(False)
        
        # Title
        title_label = tk.Label(
            title_bar,
            text=title,
            bg='#000080',
            fg='#ffffff',
            font=('MS Sans Serif', 8),
            anchor='w',
            padx=5
        )
        title_label.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        # Window buttons
        buttons_frame = tk.Frame(title_bar, bg='#000080')
        buttons_frame.pack(side=tk.RIGHT)
        
        # Minimize button
        min_btn = tk.Button(
            buttons_frame,
            text="_",
            bg='#C0C0C0',
            font=('MS Sans Serif', 8, 'bold'),
            width=3,
            height=1,
            relief=tk.RAISED,
            bd=1,
            command=lambda: window.iconify()
        )
        min_btn.pack(side=tk.LEFT)
        
        # Maximize button
        max_btn = tk.Button(
            buttons_frame,
            text="□",
            bg='#C0C0C0',
            font=('MS Sans Serif', 8),
            width=3,
            height=1,
            relief=tk.RAISED,
            bd=1,
            command=lambda: self.toggle_maximize(window)
        )
        max_btn.pack(side=tk.LEFT)
        
        # Close button
        close_btn = tk.Button(
            buttons_frame,
            text="×",
            bg='#C0C0C0',
            font=('MS Sans Serif', 10, 'bold'),
            width=3,
            height=1,
            relief=tk.RAISED,
            bd=1,
            command=lambda: self.close_window(window_id)
        )
        close_btn.pack(side=tk.LEFT)
        
        # Menu bar
        menu_bar = tk.Frame(window, bg='#C0C0C0', height=20, relief=tk.RAISED, bd=1)
        menu_bar.pack(fill=tk.X)
        menu_bar.pack_propagate(False)
        
        # Content area
        content = tk.Frame(window, bg='#C0C0C0')
        content.pack(fill=tk.BOTH, expand=True)
        
        window.content = content
        window.window_id = window_id
        
        self.windows[window_id] = window
        
        # Add to taskbar
        self.add_to_taskbar(window_id, title)
        
        # Focus window
        self.focus_window(window_id)
        
        # Handle window close
        window.protocol("WM_DELETE_WINDOW", lambda: self.close_window(window_id))
        
        # Make title bar draggable
        title_bar.bind('<Button-1>', lambda e: self.start_drag(window, e))
        title_bar.bind('<B1-Motion>', lambda e: self.on_drag(window, e))
        title_label.bind('<Button-1>', lambda e: self.start_drag(window, e))
        title_label.bind('<B1-Motion>', lambda e: self.on_drag(window, e))
        
        return window_id
    
    def start_drag(self, window, event):
        """Start window dragging"""
        window.drag_start_x = event.x_root
        window.drag_start_y = event.y_root
    
    def on_drag(self, window, event):
        """Handle window dragging"""
        if hasattr(window, 'drag_start_x'):
            x = window.winfo_x() + (event.x_root - window.drag_start_x)
            y = window.winfo_y() + (event.y_root - window.drag_start_y)
            window.geometry(f"+{x}+{y}")
            window.drag_start_x = event.x_root
            window.drag_start_y = event.y_root
    
    def toggle_maximize(self, window):
        """Toggle window maximize/restore"""
        if window.state() == 'zoomed':
            window.state('normal')
        else:
            window.state('zoomed')
    
    def add_to_taskbar(self, window_id: int, title: str):
        """Add window button to taskbar"""
        btn = tk.Button(
            self.taskbar_buttons_frame,
            text=title[:15],
            bg='#C0C0C0',
            font=('MS Sans Serif', 8),
            relief=tk.RAISED,
            bd=1,
            padx=10,
            pady=2,
            cursor='hand2',
            command=lambda: self.focus_window(window_id)
        )
        btn.pack(side=tk.LEFT, padx=1)
        self.taskbar_buttons[window_id] = btn
    
    def remove_from_taskbar(self, window_id: int):
        """Remove window button from taskbar"""
        if window_id in self.taskbar_buttons:
            self.taskbar_buttons[window_id].destroy()
            del self.taskbar_buttons[window_id]
    
    def focus_window(self, window_id: int):
        """Focus a window"""
        if window_id in self.windows:
            window = self.windows[window_id]
            window.lift()
            window.focus_set()
            self.active_window_id = window_id
            
            # Update taskbar button appearance
            for wid, btn in self.taskbar_buttons.items():
                if wid == window_id:
                    btn.config(relief=tk.SUNKEN)
                else:
                    btn.config(relief=tk.RAISED)
    
    def close_window(self, window_id: int):
        """Close a window"""
        if window_id in self.windows:
            self.windows[window_id].destroy()
            del self.windows[window_id]
            self.remove_from_taskbar(window_id)
            if self.active_window_id == window_id:
                self.active_window_id = None
    
    def launch_browser(self):
        """Launch browser in window"""
        window_id = self.create_window("PyOS Browser", 800, 600)
        window = self.windows[window_id]
        
        browser = Browser()
        browser.start()
        
        # Address bar
        addr_frame = tk.Frame(window.content, bg='#C0C0C0', pady=5)
        addr_frame.pack(fill=tk.X, padx=5, pady=5)
        
        tk.Label(addr_frame, text="Address:", bg='#C0C0C0', font=('MS Sans Serif', 8)).pack(side=tk.LEFT, padx=5)
        url_entry = tk.Entry(addr_frame, font=('MS Sans Serif', 9), width=50)
        url_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        
        def navigate():
            url = url_entry.get()
            if url:
                browser.navigate_to(url)
                content_text.delete(1.0, tk.END)
                content = browser.render_display()
                content_text.insert(tk.END, '\n'.join(content))
        
        tk.Button(addr_frame, text="Go", command=navigate, bg='#C0C0C0', font=('MS Sans Serif', 8)).pack(side=tk.LEFT, padx=5)
        
        # Content
        from tkinter import scrolledtext
        content_text = scrolledtext.ScrolledText(
            window.content,
            bg='#ffffff',
            fg='#000000',
            font=('Courier', 9),
            wrap=tk.WORD
        )
        content_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        url_entry.bind('<Return>', lambda e: navigate())
        navigate()
    
    def launch_editor(self):
        """Launch text editor in window"""
        window_id = self.create_window("PyOS Text Editor", 700, 500)
        window = self.windows[window_id]
        
        editor = TextEditor()
        
        # Toolbar
        toolbar = tk.Frame(window.content, bg='#C0C0C0', pady=2)
        toolbar.pack(fill=tk.X, padx=2, pady=2)
        
        def open_file():
            filename = filedialog.askopenfilename()
            if filename and editor.open_file(filename):
                text_area.delete(1.0, tk.END)
                text_area.insert(tk.END, '\n'.join(editor.get_content()))
        
        def save_file():
            filename = filedialog.asksaveasfilename()
            if filename:
                editor.lines = text_area.get(1.0, tk.END + '-1c').splitlines()
                editor.save_file(filename)
        
        tk.Button(toolbar, text="Open", command=open_file, bg='#C0C0C0', font=('MS Sans Serif', 8)).pack(side=tk.LEFT, padx=2)
        tk.Button(toolbar, text="Save", command=save_file, bg='#C0C0C0', font=('MS Sans Serif', 8)).pack(side=tk.LEFT, padx=2)
        
        # Text area
        from tkinter import scrolledtext
        text_area = scrolledtext.ScrolledText(
            window.content,
            bg='#ffffff',
            fg='#000000',
            font=('Courier', 10),
            wrap=tk.NONE
        )
        text_area.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
    
    def launch_calculator(self):
        """Launch calculator in window"""
        window_id = self.create_window("Calculator", 250, 300)
        window = self.windows[window_id]
        
        calc = Calculator()
        
        # Display
        display = tk.Label(
            window.content,
            text="0",
            bg='#000000',
            fg='#00ff00',
            font=('Courier', 16, 'bold'),
            anchor='e',
            padx=10,
            pady=10
        )
        display.pack(fill=tk.X, padx=5, pady=5)
        
        # Buttons
        buttons_frame = tk.Frame(window.content, bg='#C0C0C0')
        buttons_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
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
            display.config(text=calc.get_display())
        
        for i, row in enumerate(buttons):
            for j, btn_text in enumerate(row):
                if btn_text == '=' and i == 4:
                    btn = tk.Button(
                        buttons_frame,
                        text=btn_text,
                        command=lambda c=btn_text: button_click(c),
                        bg='#C0C0C0',
                        font=('MS Sans Serif', 10, 'bold'),
                        relief=tk.RAISED,
                        bd=2
                    )
                    btn.grid(row=i, column=j, padx=2, pady=2, columnspan=2, sticky='nsew')
                else:
                    btn = tk.Button(
                        buttons_frame,
                        text=btn_text,
                        command=lambda c=btn_text: button_click(c),
                        bg='#C0C0C0',
                        font=('MS Sans Serif', 10, 'bold'),
                        relief=tk.RAISED,
                        bd=2
                    )
                    btn.grid(row=i, column=j, padx=2, pady=2, sticky='nsew')
        
        for i in range(4):
            buttons_frame.columnconfigure(i, weight=1)
        for i in range(5):
            buttons_frame.rowconfigure(i, weight=1)
    
    def launch_file_manager(self):
        """Launch file manager in window"""
        window_id = self.create_window("File Manager", 600, 400)
        window = self.windows[window_id]
        
        fm = FileManager()
        
        # Path bar
        path_frame = tk.Frame(window.content, bg='#C0C0C0', pady=5)
        path_frame.pack(fill=tk.X, padx=5, pady=5)
        
        tk.Label(path_frame, text="Path:", bg='#C0C0C0', font=('MS Sans Serif', 8)).pack(side=tk.LEFT, padx=5)
        path_entry = tk.Entry(path_frame, font=('MS Sans Serif', 9), width=40)
        path_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        path_entry.insert(0, fm.get_current_path())
        
        # File list
        listbox = tk.Listbox(window.content, bg='#ffffff', fg='#000000', font=('MS Sans Serif', 9))
        listbox.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        def update_list():
            listbox.delete(0, tk.END)
            files = fm.list_files()
            for file_info in files:
                icon = "[DIR]" if file_info['is_dir'] else "[FILE]"
                listbox.insert(tk.END, f"{icon} {file_info['name']}")
        
        def on_double_click(event):
            selection = listbox.curselection()
            if selection:
                index = selection[0]
                files = fm.list_files()
                if index < len(files) and files[index]['is_dir']:
                    fm.change_directory(files[index]['name'])
                    path_entry.delete(0, tk.END)
                    path_entry.insert(0, fm.get_current_path())
                    update_list()
        
        listbox.bind('<Double-Button-1>', on_double_click)
        update_list()
    
    def launch_terminal(self):
        """Launch terminal in window"""
        window_id = self.create_window("Terminal", 700, 400)
        window = self.windows[window_id]
        
        terminal = Terminal()
        
        from tkinter import scrolledtext
        output = scrolledtext.ScrolledText(
            window.content,
            bg='#000000',
            fg='#00ff00',
            font=('Courier', 9),
            wrap=tk.WORD
        )
        output.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        entry_frame = tk.Frame(window.content, bg='#C0C0C0')
        entry_frame.pack(fill=tk.X, padx=5, pady=5)
        
        tk.Label(entry_frame, text=terminal.get_prompt(), bg='#C0C0C0', fg='#000000', font=('Courier', 9)).pack(side=tk.LEFT)
        cmd_entry = tk.Entry(entry_frame, bg='#ffffff', fg='#000000', font=('Courier', 9))
        cmd_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        
        def execute(event=None):
            cmd = cmd_entry.get()
            if cmd:
                result = terminal.execute_command(cmd)
                output.insert(tk.END, f"{terminal.get_prompt()}{cmd}\n")
                for line in result:
                    output.insert(tk.END, f"{line}\n")
                output.see(tk.END)
                cmd_entry.delete(0, tk.END)
        
        cmd_entry.bind('<Return>', execute)
        cmd_entry.focus()
        output.insert(tk.END, "PyOS Terminal - Type 'help' for commands\n\n")
    
    def open_my_computer(self):
        """Open My Computer window"""
        window_id = self.create_window("My Computer", 500, 400)
        window = self.windows[window_id]
        
        info = tk.Label(
            window.content,
            text="My Computer\n\nSystem Information:\n\n" + 
                 f"Kernel: PyOS v1.0\n" +
                 f"Processes: {self.kernel.get_system_info()['total_processes']}\n" +
                 f"Memory: {self.kernel.get_system_info()['free_memory'] // (1024**2)} MB free",
            bg='#C0C0C0',
            font=('MS Sans Serif', 10),
            justify=tk.LEFT,
            padx=20,
            pady=20
        )
        info.pack(expand=True)
    
    def open_recycle_bin(self):
        """Open Recycle Bin"""
        window_id = self.create_window("Recycle Bin", 400, 300)
        window = self.windows[window_id]
        
        info = tk.Label(
            window.content,
            text="Recycle Bin\n\n(Empty)",
            bg='#C0C0C0',
            font=('MS Sans Serif', 10),
            padx=20,
            pady=20
        )
        info.pack(expand=True)
    
    def show_system_info(self):
        """Show system information"""
        window_id = self.create_window("System Information", 500, 400)
        window = self.windows[window_id]
        
        sys_info = self.kernel.get_system_info()
        info_text = f"""PyOS System Information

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
        
        info = tk.Label(
            window.content,
            text=info_text,
            bg='#C0C0C0',
            font=('Courier', 9),
            justify=tk.LEFT,
            padx=20,
            pady=20
        )
        info.pack(expand=True)
    
    def shutdown(self):
        """Shutdown PyOS"""
        if messagebox.askyesno("Shut Down", "Are you sure you want to shut down PyOS?"):
            self.root.quit()

def main():
    """Launch Windows-like PyOS"""
    root = tk.Tk()
    app = WindowsOS(root)
    root.mainloop()

if __name__ == "__main__":
    main()

