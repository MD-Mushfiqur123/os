"""
PyOS File Manager - File browser and manager
"""
import os
from typing import List, Optional, Dict
from pathlib import Path

class FileManager:
    def __init__(self, root_path: str = "."):
        self.current_path = Path(root_path).resolve()
        self.selected_index = 0
        self.view_mode = "list"  # list or details
        self.show_hidden = False
    
    def get_current_path(self) -> str:
        """Get current directory path"""
        return str(self.current_path)
    
    def list_files(self) -> List[Dict[str, any]]:
        """List files in current directory"""
        files = []
        try:
            if self.current_path.exists() and self.current_path.is_dir():
                items = sorted(self.current_path.iterdir(), key=lambda x: (not x.is_dir(), x.name.lower()))
                for item in items:
                    if not self.show_hidden and item.name.startswith('.'):
                        continue
                    
                    file_info = {
                        'name': item.name,
                        'is_dir': item.is_dir(),
                        'size': item.stat().st_size if item.is_file() else 0,
                        'path': str(item)
                    }
                    files.append(file_info)
        except PermissionError:
            pass
        return files
    
    def change_directory(self, path: str) -> bool:
        """Change directory"""
        new_path = self.current_path / path if not os.path.isabs(path) else Path(path)
        try:
            if new_path.exists() and new_path.is_dir():
                self.current_path = new_path.resolve()
                self.selected_index = 0
                return True
        except:
            pass
        return False
    
    def navigate_up(self) -> bool:
        """Navigate to parent directory"""
        if self.current_path.parent != self.current_path:
            self.current_path = self.current_path.parent
            self.selected_index = 0
            return True
        return False
    
    def get_file_info(self, filename: str) -> Optional[Dict]:
        """Get file information"""
        file_path = self.current_path / filename
        try:
            if file_path.exists():
                stat = file_path.stat()
                return {
                    'name': file_path.name,
                    'size': stat.st_size,
                    'is_dir': file_path.is_dir(),
                    'is_file': file_path.is_file(),
                    'modified': stat.st_mtime,
                    'permissions': oct(stat.st_mode)[-3:]
                }
        except:
            pass
        return None
    
    def format_size(self, size: int) -> str:
        """Format file size"""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size < 1024.0:
                return f"{size:.1f} {unit}"
            size /= 1024.0
        return f"{size:.1f} PB"
    
    def get_display_lines(self, width: int, height: int) -> List[str]:
        """Get display lines for file manager"""
        lines = []
        
        # Header
        path_str = str(self.current_path)
        if len(path_str) > width - 4:
            path_str = "..." + path_str[-(width - 7):]
        lines.append(f"Path: {path_str}")
        lines.append("─" * width)
        
        # File list
        files = self.list_files()
        visible_files = files[self.selected_index:self.selected_index + height - 5]
        
        for i, file_info in enumerate(visible_files):
            idx = self.selected_index + i
            marker = ">" if idx == self.selected_index else " "
            
            name = file_info['name']
            if file_info['is_dir']:
                name = f"[{name}]"
            
            if self.view_mode == "list":
                line = f"{marker} {name}"
            else:
                size_str = self.format_size(file_info['size']) if not file_info['is_dir'] else "<DIR>"
                line = f"{marker} {name:<30} {size_str:>10}"
            
            if len(line) > width - 2:
                line = line[:width - 4] + "..."
            
            lines.append(line)
        
        # Footer
        lines.append("─" * width)
        lines.append(f"Files: {len(files)} | Selected: {self.selected_index + 1}")
        
        return lines

