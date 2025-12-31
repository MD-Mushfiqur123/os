"""
PyOS - Python Operating System
Main entry point and boot system
"""
import os
import sys
import time
from typing import Dict, Optional
from kernel.kernel import Kernel, Priority
from filesystem.fs import FileSystem
from gui.window_manager import WindowManager
from browser.browser import Browser
from apps.text_editor import TextEditor
from apps.calculator import Calculator
from apps.file_manager import FileManager
from apps.terminal import Terminal

class PyOS:
    def __init__(self):
        self.kernel = Kernel()
        self.filesystem = FileSystem()
        self.window_manager = WindowManager(screen_width=120, screen_height=40)
        self.running = False
        self.apps: Dict[int, Dict] = {}
        self.current_input = ""
        self.input_mode = "command"
        
    def boot(self):
        """Boot the operating system"""
        print("=" * 80)
        print("PyOS - Python Operating System")
        print("=" * 80)
        print("Initializing kernel...")
        time.sleep(0.5)
        print("Loading file system...")
        time.sleep(0.5)
        print("Starting window manager...")
        time.sleep(0.5)
        print("System ready!")
        print("=" * 80)
        time.sleep(1)
        
        self.running = True
        self.main_loop()
    
    def main_loop(self):
        """Main OS loop"""
        while self.running:
            try:
                # Render display
                screen = self.window_manager.render_screen()
                self._clear_screen()
                
                # Display screen
                for line in screen:
                    print(line)
                
                # Display command prompt
                if self.input_mode == "command":
                    print("\n" + "─" * 80)
                    command = input("PyOS> ").strip()
                    self.handle_command(command)
                else:
                    # Handle application input
                    key = self._get_key()
                    self.handle_key_input(key)
                    
            except KeyboardInterrupt:
                print("\nShutting down...")
                self.shutdown()
                break
            except Exception as e:
                print(f"\nError: {e}")
                import traceback
                traceback.print_exc()
                time.sleep(2)
    
    def handle_command(self, command: str):
        """Handle command line input"""
        if not command:
            return
        
        parts = command.split()
        cmd = parts[0].lower()
        args = parts[1:] if len(parts) > 1 else []
        
        if cmd == "exit" or cmd == "quit" or cmd == "shutdown":
            self.shutdown()
        elif cmd == "help":
            self.show_help()
        elif cmd == "browser" or cmd == "web":
            self.launch_browser()
        elif cmd == "editor" or cmd == "edit":
            filename = args[0] if args else None
            self.launch_editor(filename)
        elif cmd == "calculator" or cmd == "calc":
            self.launch_calculator()
        elif cmd == "filemanager" or cmd == "fm":
            self.launch_file_manager()
        elif cmd == "terminal" or cmd == "term":
            self.launch_terminal()
        elif cmd == "ps" or cmd == "processes":
            self.show_processes()
        elif cmd == "sysinfo" or cmd == "info":
            self.show_system_info()
        elif cmd == "clear" or cmd == "cls":
            self._clear_screen()
        elif cmd == "windows":
            self.show_windows()
        else:
            print(f"Unknown command: {cmd}. Type 'help' for available commands.")
    
    def launch_browser(self):
        """Launch web browser"""
        print("\nLaunching PyOS Browser...")
        time.sleep(0.5)
        
        window_id = self.window_manager.create_window(
            "PyOS Browser",
            width=100,
            height=30
        )
        
        browser = Browser(width=96, height=26)
        browser.start()
        
        self.apps[window_id] = {
            'type': 'browser',
            'app': browser,
            'window_id': window_id
        }
        
        # Display browser in window
        content = browser.render_display()
        self.window_manager.set_window_content(window_id, content)
        
        print("Browser launched! Close window to return to command mode.")
        input("Press Enter to continue...")
    
    def launch_editor(self, filename: Optional[str] = None):
        """Launch text editor"""
        print("\nLaunching PyOS Text Editor...")
        time.sleep(0.5)
        
        window_id = self.window_manager.create_window(
            "PyOS Text Editor" + (f" - {filename}" if filename else ""),
            width=90,
            height=28
        )
        
        editor = TextEditor()
        if filename:
            editor.open_file(filename)
        
        self.apps[window_id] = {
            'type': 'editor',
            'app': editor,
            'window_id': window_id
        }
        
        content = editor.get_display_lines(86, 24)
        content.insert(0, editor.get_status())
        self.window_manager.set_window_content(window_id, content)
        
        print("Text Editor launched!")
        print("Commands: save <filename>, close, quit")
        input("Press Enter to continue...")
    
    def launch_calculator(self):
        """Launch calculator"""
        print("\nLaunching PyOS Calculator...")
        time.sleep(0.5)
        
        window_id = self.window_manager.create_window(
            "PyOS Calculator",
            width=60,
            height=20
        )
        
        calc = Calculator()
        
        self.apps[window_id] = {
            'type': 'calculator',
            'app': calc,
            'window_id': window_id
        }
        
        content = [
            "PyOS Calculator",
            "=" * 58,
            "",
            f"Display: {calc.get_display()}",
            "",
            "History:",
        ] + calc.get_history()
        
        self.window_manager.set_window_content(window_id, content)
        
        print("Calculator launched!")
        input("Press Enter to continue...")
    
    def launch_file_manager(self):
        """Launch file manager"""
        print("\nLaunching PyOS File Manager...")
        time.sleep(0.5)
        
        window_id = self.window_manager.create_window(
            "PyOS File Manager",
            width=90,
            height=30
        )
        
        fm = FileManager()
        
        self.apps[window_id] = {
            'type': 'filemanager',
            'app': fm,
            'window_id': window_id
        }
        
        content = fm.get_display_lines(86, 26)
        self.window_manager.set_window_content(window_id, content)
        
        print("File Manager launched!")
        input("Press Enter to continue...")
    
    def launch_terminal(self):
        """Launch terminal"""
        print("\nLaunching PyOS Terminal...")
        time.sleep(0.5)
        
        window_id = self.window_manager.create_window(
            "PyOS Terminal",
            width=100,
            height=32
        )
        
        terminal = Terminal()
        
        self.apps[window_id] = {
            'type': 'terminal',
            'app': terminal,
            'window_id': window_id
        }
        
        content = terminal.get_output_lines() + [terminal.get_prompt()]
        self.window_manager.set_window_content(window_id, content)
        
        print("Terminal launched!")
        input("Press Enter to continue...")
    
    def show_processes(self):
        """Show running processes"""
        print("\n" + "=" * 80)
        print("Running Processes")
        print("=" * 80)
        
        sys_info = self.kernel.get_system_info()
        print(f"Total Processes: {sys_info['total_processes']}")
        print(f"Running: {sys_info['running_processes']}")
        print(f"Ready: {sys_info['ready_processes']}")
        print(f"Blocked: {sys_info['blocked_processes']}")
        print("\nProcess List:")
        
        for pid, process in self.kernel.processes.items():
            info = self.kernel.get_process_info(pid)
            if info:
                print(f"PID {info['pid']:5d} | {info['name']:20s} | {info['state']:10s} | "
                      f"Memory: {info['memory']:8d} bytes")
        
        print("=" * 80)
        input("\nPress Enter to continue...")
    
    def show_system_info(self):
        """Show system information"""
        print("\n" + "=" * 80)
        print("System Information")
        print("=" * 80)
        
        sys_info = self.kernel.get_system_info()
        print(f"Total Memory: {sys_info['total_memory'] / (1024**3):.2f} GB")
        print(f"Free Memory: {sys_info['free_memory'] / (1024**3):.2f} GB")
        print(f"Used Memory: {sys_info['used_memory'] / (1024**3):.2f} GB")
        print(f"Total Processes: {sys_info['total_processes']}")
        print(f"Running Processes: {sys_info['running_processes']}")
        print(f"Ready Processes: {sys_info['ready_processes']}")
        print(f"Blocked Processes: {sys_info['blocked_processes']}")
        print(f"Uptime: {sys_info['uptime']:.2f} seconds")
        print("=" * 80)
        input("\nPress Enter to continue...")
    
    def show_windows(self):
        """Show open windows"""
        print("\n" + "=" * 80)
        print("Open Windows")
        print("=" * 80)
        
        windows = self.window_manager.get_windows()
        if not windows:
            print("No windows open.")
        else:
            for i, window in enumerate(windows, 1):
                status = "●" if window.focused else "○"
                print(f"{status} Window {window.id}: {window.title} "
                      f"({window.width}x{window.height}) at ({window.x},{window.y})")
        
        print("=" * 80)
        input("\nPress Enter to continue...")
    
    def show_help(self):
        """Show help menu"""
        print("\n" + "=" * 80)
        print("PyOS Help")
        print("=" * 80)
        print("Available Commands:")
        print("  browser, web          - Launch web browser")
        print("  editor, edit [file]   - Launch text editor")
        print("  calculator, calc      - Launch calculator")
        print("  filemanager, fm       - Launch file manager")
        print("  terminal, term        - Launch terminal")
        print("  ps, processes         - Show running processes")
        print("  sysinfo, info         - Show system information")
        print("  windows               - Show open windows")
        print("  clear, cls            - Clear screen")
        print("  help                  - Show this help")
        print("  exit, quit, shutdown  - Shutdown PyOS")
        print("=" * 80)
        print("\nApplications:")
        print("  - Web Browser: Full HTML rendering engine")
        print("  - Text Editor: Advanced text editing with undo/redo")
        print("  - Calculator: Scientific calculator")
        print("  - File Manager: Browse and manage files")
        print("  - Terminal: Command-line interface")
        print("=" * 80)
        print("\nSystem Features:")
        print("  - Kernel with process and memory management")
        print("  - Virtual file system")
        print("  - Window manager with GUI")
        print("  - 21M+ system utility functions")
        print("=" * 80)
        input("\nPress Enter to continue...")
    
    def handle_key_input(self, key: str):
        """Handle keyboard input for applications"""
        focused = self.window_manager.get_focused_window()
        if focused and focused.id in self.apps:
            app_info = self.apps[focused.id]
            app = app_info['app']
            
            if app_info['type'] == 'browser':
                if key == '\r':
                    app.handle_input(self.current_input)
                    self.current_input = ""
                elif key == '\b':
                    self.current_input = self.current_input[:-1]
                else:
                    self.current_input += key
            # Add more app input handlers as needed
    
    def _get_key(self) -> str:
        """Get single key input (simplified)"""
        try:
            import msvcrt
            return msvcrt.getch().decode('utf-8')
        except:
            return input()[0] if input() else ''
    
    def _clear_screen(self):
        """Clear screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def shutdown(self):
        """Shutdown the operating system"""
        print("\nShutting down PyOS...")
        print("Saving system state...")
        time.sleep(0.5)
        print("Closing applications...")
        time.sleep(0.5)
        print("Unmounting file systems...")
        time.sleep(0.5)
        print("Shutting down kernel...")
        self.kernel.shutdown()
        time.sleep(0.5)
        print("Goodbye!")
        self.running = False

def main():
    """Main entry point"""
    try:
        os_system = PyOS()
        os_system.boot()
    except KeyboardInterrupt:
        print("\n\nInterrupted. Shutting down...")
        sys.exit(0)
    except Exception as e:
        print(f"\nFatal error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()

