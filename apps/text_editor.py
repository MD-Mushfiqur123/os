"""
PyOS Text Editor - Full-featured text editor
"""
from typing import List, Optional

class TextEditor:
    def __init__(self):
        self.lines: List[str] = []
        self.cursor_x = 0
        self.cursor_y = 0
        self.filename: Optional[str] = None
        self.modified = False
        self.clipboard = ""
        self.undo_stack: List[List[str]] = []
        self.redo_stack: List[List[str]] = []
    
    def new_file(self):
        """Create new file"""
        self.save_state()
        self.lines = [""]
        self.cursor_x = 0
        self.cursor_y = 0
        self.filename = None
        self.modified = False
    
    def open_file(self, filename: str) -> bool:
        """Open file"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                self.lines = f.read().splitlines()
                if not self.lines:
                    self.lines = [""]
                self.cursor_x = 0
                self.cursor_y = 0
                self.filename = filename
                self.modified = False
                return True
        except:
            return False
    
    def save_file(self, filename: Optional[str] = None) -> bool:
        """Save file"""
        save_as = filename or self.filename
        if not save_as:
            return False
        
        try:
            with open(save_as, 'w', encoding='utf-8') as f:
                f.write('\n'.join(self.lines))
            self.filename = save_as
            self.modified = False
            return True
        except:
            return False
    
    def save_state(self):
        """Save state for undo"""
        self.undo_stack.append(self.lines.copy())
        if len(self.undo_stack) > 50:
            self.undo_stack.pop(0)
        self.redo_stack.clear()
    
    def undo(self):
        """Undo last change"""
        if self.undo_stack:
            self.redo_stack.append(self.lines.copy())
            self.lines = self.undo_stack.pop()
            self.cursor_x = min(self.cursor_x, len(self.lines[self.cursor_y]) if self.cursor_y < len(self.lines) else 0)
    
    def redo(self):
        """Redo last undo"""
        if self.redo_stack:
            self.undo_stack.append(self.lines.copy())
            self.lines = self.redo_stack.pop()
            self.cursor_x = min(self.cursor_x, len(self.lines[self.cursor_y]) if self.cursor_y < len(self.lines) else 0)
    
    def insert_char(self, char: str):
        """Insert character at cursor"""
        if not self.lines:
            self.lines = [""]
        
        if self.cursor_y >= len(self.lines):
            self.lines.extend([""] * (self.cursor_y - len(self.lines) + 1))
        
        line = self.lines[self.cursor_y]
        self.lines[self.cursor_y] = line[:self.cursor_x] + char + line[self.cursor_x:]
        self.cursor_x += len(char)
        self.modified = True
    
    def insert_newline(self):
        """Insert newline at cursor"""
        if not self.lines:
            self.lines = [""]
        
        if self.cursor_y >= len(self.lines):
            self.lines.extend([""] * (self.cursor_y - len(self.lines) + 1))
        
        line = self.lines[self.cursor_y]
        new_line = line[self.cursor_x:]
        self.lines[self.cursor_y] = line[:self.cursor_x]
        self.lines.insert(self.cursor_y + 1, new_line)
        self.cursor_y += 1
        self.cursor_x = 0
        self.modified = True
    
    def delete_char(self, forward: bool = True):
        """Delete character"""
        if not self.lines:
            return
        
        if self.cursor_y >= len(self.lines):
            return
        
        line = self.lines[self.cursor_y]
        if forward:
            if self.cursor_x < len(line):
                self.lines[self.cursor_y] = line[:self.cursor_x] + line[self.cursor_x + 1:]
                self.modified = True
            elif self.cursor_y < len(self.lines) - 1:
                # Merge with next line
                self.lines[self.cursor_y] += self.lines[self.cursor_y + 1]
                del self.lines[self.cursor_y + 1]
                self.modified = True
        else:
            if self.cursor_x > 0:
                self.lines[self.cursor_y] = line[:self.cursor_x - 1] + line[self.cursor_x:]
                self.cursor_x -= 1
                self.modified = True
            elif self.cursor_y > 0:
                # Merge with previous line
                prev_len = len(self.lines[self.cursor_y - 1])
                self.lines[self.cursor_y - 1] += self.lines[self.cursor_y]
                del self.lines[self.cursor_y]
                self.cursor_y -= 1
                self.cursor_x = prev_len
                self.modified = True
    
    def move_cursor(self, dx: int, dy: int):
        """Move cursor"""
        self.cursor_y = max(0, min(self.cursor_y + dy, len(self.lines) - 1))
        max_x = len(self.lines[self.cursor_y]) if self.cursor_y < len(self.lines) else 0
        self.cursor_x = max(0, min(self.cursor_x + dx, max_x))
    
    def copy(self) -> str:
        """Copy selection (simplified - copies current line)"""
        if self.cursor_y < len(self.lines):
            self.clipboard = self.lines[self.cursor_y]
        return self.clipboard
    
    def paste(self):
        """Paste from clipboard"""
        if self.clipboard:
            self.insert_char(self.clipboard)
    
    def cut(self):
        """Cut selection"""
        self.copy()
        if self.cursor_y < len(self.lines):
            self.lines[self.cursor_y] = ""
            self.cursor_x = 0
            self.modified = True
    
    def find(self, text: str) -> List[tuple]:
        """Find text occurrences"""
        results = []
        for y, line in enumerate(self.lines):
            x = 0
            while True:
                x = line.find(text, x)
                if x == -1:
                    break
                results.append((y, x))
                x += 1
        return results
    
    def replace(self, old_text: str, new_text: str) -> int:
        """Replace text occurrences"""
        count = 0
        for y, line in enumerate(self.lines):
            if old_text in line:
                self.lines[y] = line.replace(old_text, new_text)
                count += line.count(old_text)
                self.modified = True
        return count
    
    def get_content(self) -> List[str]:
        """Get editor content"""
        return self.lines
    
    def get_display_lines(self, width: int, height: int) -> List[str]:
        """Get lines for display"""
        display = []
        start_y = max(0, self.cursor_y - height // 2)
        end_y = min(len(self.lines), start_y + height - 2)
        
        for y in range(start_y, end_y):
            line = self.lines[y]
            # Word wrap if needed
            if len(line) > width - 4:
                while len(line) > width - 4:
                    display.append("  " + line[:width - 4])
                    line = line[width - 4:]
                if line:
                    display.append("  " + line)
            else:
                display.append("  " + line)
        
        return display
    
    def get_status(self) -> str:
        """Get status bar text"""
        status = f"Line {self.cursor_y + 1}/{len(self.lines)}, Col {self.cursor_x + 1}"
        if self.filename:
            status += f" | {self.filename}"
        if self.modified:
            status += " [Modified]"
        return status

