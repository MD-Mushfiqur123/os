"""
PyOS Terminal - Command line interface
"""
import os
import subprocess
from typing import List, Optional
from pathlib import Path

class Terminal:
    def __init__(self):
        self.current_directory = os.getcwd()
        self.history: List[str] = []
        self.history_index = -1
        self.output_lines: List[str] = []
        self.prompt = "$ "
        self.environment = os.environ.copy()
    
    def execute_command(self, command: str) -> List[str]:
        """Execute a command"""
        if not command.strip():
            return []
        
        # Add to history
        if not self.history or self.history[-1] != command:
            self.history.append(command)
            self.history_index = len(self.history)
        
        parts = command.strip().split()
        if not parts:
            return []
        
        cmd = parts[0]
        args = parts[1:]
        
        # Built-in commands
        if cmd == "cd":
            return self._cmd_cd(args)
        elif cmd == "ls" or cmd == "dir":
            return self._cmd_ls(args)
        elif cmd == "pwd":
            return [self.current_directory]
        elif cmd == "echo":
            return [" ".join(args)]
        elif cmd == "clear" or cmd == "cls":
            self.output_lines.clear()
            return []
        elif cmd == "help":
            return self._cmd_help()
        elif cmd == "history":
            return self._cmd_history()
        elif cmd == "mkdir":
            return self._cmd_mkdir(args)
        elif cmd == "rmdir":
            return self._cmd_rmdir(args)
        elif cmd == "rm":
            return self._cmd_rm(args)
        elif cmd == "cat":
            return self._cmd_cat(args)
        elif cmd == "touch":
            return self._cmd_touch(args)
        elif cmd == "whoami":
            return [self.environment.get("USER", "user")]
        elif cmd == "date":
            import datetime
            return [str(datetime.datetime.now())]
        elif cmd == "env":
            return [f"{k}={v}" for k, v in self.environment.items()]
        else:
            # Try to execute as system command
            try:
                result = subprocess.run(
                    [cmd] + args,
                    cwd=self.current_directory,
                    capture_output=True,
                    text=True,
                    timeout=5,
                    env=self.environment
                )
                output = []
                if result.stdout:
                    output.extend(result.stdout.strip().split('\n'))
                if result.stderr:
                    output.extend([f"Error: {line}" for line in result.stderr.strip().split('\n')])
                return output if output else [f"Exit code: {result.returncode}"]
            except FileNotFoundError:
                return [f"Command not found: {cmd}"]
            except subprocess.TimeoutExpired:
                return ["Command timed out"]
            except Exception as e:
                return [f"Error: {str(e)}"]
    
    def _cmd_cd(self, args: List[str]) -> List[str]:
        """Change directory"""
        if not args:
            home = self.environment.get("HOME", os.path.expanduser("~"))
            new_dir = home
        else:
            new_dir = args[0]
        
        new_path = Path(self.current_directory) / new_dir
        if not new_path.is_absolute():
            new_path = Path(self.current_directory).resolve() / new_dir
        
        try:
            if new_path.exists() and new_path.is_dir():
                self.current_directory = str(new_path.resolve())
                return []
            else:
                return [f"No such directory: {new_dir}"]
        except Exception as e:
            return [f"Error: {str(e)}"]
    
    def _cmd_ls(self, args: List[str]) -> List[str]:
        """List directory"""
        show_all = "-a" in args or "--all" in args
        long_format = "-l" in args or "--long" in args
        
        path = Path(self.current_directory)
        if args and not args[0].startswith("-"):
            path = Path(self.current_directory) / args[0]
        
        try:
            items = sorted(path.iterdir())
            files = []
            for item in items:
                if not show_all and item.name.startswith('.'):
                    continue
                
                if long_format:
                    stat = item.stat()
                    size = stat.st_size
                    mode = oct(stat.st_mode)[-3:]
                    file_type = "d" if item.is_dir() else "-"
                    files.append(f"{file_type}{mode} {size:>10} {item.name}")
                else:
                    files.append(item.name)
            return files if files else ["(empty)"]
        except Exception as e:
            return [f"Error: {str(e)}"]
    
    def _cmd_help(self) -> List[str]:
        """Show help"""
        return [
            "PyOS Terminal - Available commands:",
            "  cd [dir]     - Change directory",
            "  ls [dir]     - List directory",
            "  pwd          - Print working directory",
            "  echo [text]  - Echo text",
            "  clear        - Clear screen",
            "  mkdir [dir]  - Create directory",
            "  rmdir [dir]  - Remove directory",
            "  rm [file]    - Remove file",
            "  cat [file]   - Display file",
            "  touch [file] - Create file",
            "  whoami       - Show current user",
            "  date         - Show date/time",
            "  env          - Show environment",
            "  history      - Show command history",
            "  help         - Show this help"
        ]
    
    def _cmd_history(self) -> List[str]:
        """Show command history"""
        return [f"{i+1}: {cmd}" for i, cmd in enumerate(self.history[-20:])]
    
    def _cmd_mkdir(self, args: List[str]) -> List[str]:
        """Create directory"""
        if not args:
            return ["Usage: mkdir <directory>"]
        
        for dirname in args:
            new_dir = Path(self.current_directory) / dirname
            try:
                new_dir.mkdir(exist_ok=True)
            except Exception as e:
                return [f"Error creating {dirname}: {str(e)}"]
        return []
    
    def _cmd_rmdir(self, args: List[str]) -> List[str]:
        """Remove directory"""
        if not args:
            return ["Usage: rmdir <directory>"]
        
        for dirname in args:
            dir_path = Path(self.current_directory) / dirname
            try:
                dir_path.rmdir()
            except Exception as e:
                return [f"Error removing {dirname}: {str(e)}"]
        return []
    
    def _cmd_rm(self, args: List[str]) -> List[str]:
        """Remove file"""
        if not args:
            return ["Usage: rm <file>"]
        
        for filename in args:
            file_path = Path(self.current_directory) / filename
            try:
                if file_path.is_file():
                    file_path.unlink()
                else:
                    return [f"{filename} is not a file"]
            except Exception as e:
                return [f"Error removing {filename}: {str(e)}"]
        return []
    
    def _cmd_cat(self, args: List[str]) -> List[str]:
        """Display file contents"""
        if not args:
            return ["Usage: cat <file>"]
        
        output = []
        for filename in args:
            file_path = Path(self.current_directory) / filename
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    output.extend(f.read().splitlines())
            except Exception as e:
                output.append(f"Error reading {filename}: {str(e)}")
        return output
    
    def _cmd_touch(self, args: List[str]) -> List[str]:
        """Create file"""
        if not args:
            return ["Usage: touch <file>"]
        
        for filename in args:
            file_path = Path(self.current_directory) / filename
            try:
                file_path.touch()
            except Exception as e:
                return [f"Error creating {filename}: {str(e)}"]
        return []
    
    def get_prompt(self) -> str:
        """Get command prompt"""
        return f"{self.current_directory}{self.prompt}"
    
    def get_output_lines(self) -> List[str]:
        """Get output lines"""
        return self.output_lines[-50:]  # Last 50 lines
    
    def add_output(self, lines: List[str]):
        """Add output lines"""
        self.output_lines.extend(lines)
        if len(self.output_lines) > 1000:
            self.output_lines = self.output_lines[-1000:]

