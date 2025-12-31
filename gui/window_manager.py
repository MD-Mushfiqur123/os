"""
PyOS GUI System - Window Manager and Display Server
"""
from typing import Dict, List, Optional, Callable
from dataclasses import dataclass
from enum import Enum
import time

class WindowState(Enum):
    NORMAL = "normal"
    MINIMIZED = "minimized"
    MAXIMIZED = "maximized"
    HIDDEN = "hidden"

@dataclass
class Window:
    id: int
    title: str
    x: int
    y: int
    width: int
    height: int
    state: WindowState
    content: List[str]
    z_index: int
    focused: bool
    closable: bool
    minimizable: bool
    maximizable: bool
    resizable: bool
    on_close: Optional[Callable] = None
    on_resize: Optional[Callable] = None

class WindowManager:
    def __init__(self, screen_width: int = 120, screen_height: int = 40):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.windows: Dict[int, Window] = {}
        self.window_counter = 1
        self.focused_window_id: Optional[int] = None
        self.desktop_background = " " * (screen_width * screen_height)
        self.taskbar_height = 3
        self.available_height = screen_height - self.taskbar_height
    
    def create_window(self, title: str, width: int = 60, height: int = 20,
                     x: Optional[int] = None, y: Optional[int] = None,
                     closable: bool = True, minimizable: bool = True,
                     maximizable: bool = True, resizable: bool = True) -> int:
        """Create a new window"""
        window_id = self.window_counter
        self.window_counter += 1
        
        if x is None:
            x = (self.screen_width - width) // 2
        if y is None:
            y = (self.available_height - height) // 2
        
        window = Window(
            id=window_id,
            title=title,
            x=max(0, min(x, self.screen_width - width)),
            y=max(0, min(y, self.available_height - height)),
            width=width,
            height=height,
            state=WindowState.NORMAL,
            content=[],
            z_index=window_id,
            focused=True,
            closable=closable,
            minimizable=minimizable,
            maximizable=maximizable,
            resizable=resizable
        )
        
        self.windows[window_id] = window
        self.focus_window(window_id)
        return window_id
    
    def close_window(self, window_id: int) -> bool:
        """Close a window"""
        if window_id in self.windows:
            window = self.windows[window_id]
            if window.on_close:
                window.on_close()
            del self.windows[window_id]
            
            if self.focused_window_id == window_id:
                self.focused_window_id = None
                # Focus topmost window
                if self.windows:
                    top_window = max(self.windows.values(), key=lambda w: w.z_index)
                    self.focus_window(top_window.id)
            return True
        return False
    
    def focus_window(self, window_id: int) -> bool:
        """Focus a window"""
        if window_id in self.windows:
            # Unfocus all windows
            for window in self.windows.values():
                window.focused = False
            
            window = self.windows[window_id]
            window.focused = True
            window.z_index = max(w.z_index for w in self.windows.values()) + 1
            self.focused_window_id = window_id
            return True
        return False
    
    def minimize_window(self, window_id: int) -> bool:
        """Minimize a window"""
        if window_id in self.windows:
            window = self.windows[window_id]
            if window.minimizable:
                window.state = WindowState.MINIMIZED
                if self.focused_window_id == window_id:
                    self.focused_window_id = None
                return True
        return False
    
    def maximize_window(self, window_id: int) -> bool:
        """Maximize a window"""
        if window_id in self.windows:
            window = self.windows[window_id]
            if window.maximizable:
                window.state = WindowState.MAXIMIZED
                window.x = 0
                window.y = 0
                window.width = self.screen_width
                window.height = self.available_height
                return True
        return False
    
    def restore_window(self, window_id: int) -> bool:
        """Restore window from minimized/maximized"""
        if window_id in self.windows:
            window = self.windows[window_id]
            window.state = WindowState.NORMAL
            # Restore original size (would need to store it)
            return True
        return False
    
    def resize_window(self, window_id: int, width: int, height: int) -> bool:
        """Resize a window"""
        if window_id in self.windows:
            window = self.windows[window_id]
            if window.resizable:
                window.width = max(20, min(width, self.screen_width))
                window.height = max(5, min(height, self.available_height))
                if window.on_resize:
                    window.on_resize(width, height)
                return True
        return False
    
    def move_window(self, window_id: int, x: int, y: int) -> bool:
        """Move a window"""
        if window_id in self.windows:
            window = self.windows[window_id]
            if window.state == WindowState.NORMAL:
                window.x = max(0, min(x, self.screen_width - window.width))
                window.y = max(0, min(y, self.available_height - window.height))
                return True
        return False
    
    def set_window_content(self, window_id: int, content: List[str]):
        """Set window content"""
        if window_id in self.windows:
            self.windows[window_id].content = content
    
    def render_screen(self) -> List[str]:
        """Render entire screen with all windows"""
        # Initialize screen buffer
        screen = [[' ' for _ in range(self.screen_width)] for _ in range(self.screen_height)]
        
        # Render desktop background
        for y in range(self.available_height):
            for x in range(self.screen_width):
                screen[y][x] = ' '
        
        # Render windows in z-order
        sorted_windows = sorted(self.windows.values(), key=lambda w: w.z_index)
        for window in sorted_windows:
            if window.state != WindowState.MINIMIZED:
                self._render_window(screen, window)
        
        # Render taskbar
        self._render_taskbar(screen)
        
        # Convert to list of strings
        return [''.join(row) for row in screen]
    
    def _render_window(self, screen: List[List[str]], window: Window):
        """Render a single window"""
        x = window.x
        y = window.y
        width = window.width
        height = window.height
        
        # Window border characters
        if window.focused:
            h_char = '═'
            v_char = '║'
            tl_char = '╔'
            tr_char = '╗'
            bl_char = '╚'
            br_char = '╝'
        else:
            h_char = '─'
            v_char = '│'
            tl_char = '┌'
            tr_char = '┐'
            bl_char = '└'
            br_char = '┘'
        
        # Title bar
        title_bar = window.title[:width - 6]
        title_with_buttons = f" {title_bar} "
        if window.closable:
            title_with_buttons += "[X]"
        else:
            title_with_buttons += "   "
        
        title_with_buttons = title_with_buttons[:width - 2]
        
        # Top border
        if y < len(screen):
            if x < len(screen[y]):
                screen[y][x] = tl_char
                for i in range(1, width - 1):
                    if x + i < len(screen[y]):
                        screen[y][x + i] = h_char
                if x + width - 1 < len(screen[y]):
                    screen[y][x + width - 1] = tr_char
        
        # Title bar
        if y + 1 < len(screen) and x + 1 < len(screen[y + 1]):
            title_x = x + 1
            for i, char in enumerate(title_with_buttons):
                if title_x + i < len(screen[y + 1]) and title_x + i < width - 1:
                    screen[y + 1][title_x + i] = char
        
        # Content area
        content_lines = window.content[:height - 3]
        for line_idx, line in enumerate(content_lines):
            screen_y = y + 2 + line_idx
            if screen_y < len(screen):
                if x < len(screen[screen_y]):
                    screen[screen_y][x] = v_char
                content_x = x + 1
                for i, char in enumerate(line[:width - 2]):
                    if content_x + i < len(screen[screen_y]) and content_x + i < width - 1:
                        screen[screen_y][content_x + i] = char
                # Fill rest with spaces
                for i in range(len(line), width - 2):
                    if content_x + i < len(screen[screen_y]) and content_x + i < width - 1:
                        screen[screen_y][content_x + i] = ' '
                if x + width - 1 < len(screen[screen_y]):
                    screen[screen_y][x + width - 1] = v_char
        
        # Fill empty content lines
        for line_idx in range(len(content_lines), height - 3):
            screen_y = y + 2 + line_idx
            if screen_y < len(screen):
                if x < len(screen[screen_y]):
                    screen[screen_y][x] = v_char
                for i in range(width - 2):
                    if x + 1 + i < len(screen[screen_y]) and x + 1 + i < width - 1:
                        screen[screen_y][x + 1 + i] = ' '
                if x + width - 1 < len(screen[screen_y]):
                    screen[screen_y][x + width - 1] = v_char
        
        # Bottom border
        bottom_y = y + height - 1
        if bottom_y < len(screen):
            if x < len(screen[bottom_y]):
                screen[bottom_y][x] = bl_char
                for i in range(1, width - 1):
                    if x + i < len(screen[bottom_y]):
                        screen[bottom_y][x + i] = h_char
                if x + width - 1 < len(screen[bottom_y]):
                    screen[bottom_y][x + width - 1] = br_char
    
    def _render_taskbar(self, screen: List[List[str]]):
        """Render taskbar"""
        taskbar_y = self.available_height
        
        # Taskbar border
        for x in range(self.screen_width):
            screen[taskbar_y][x] = '═'
        
        # Window buttons
        x_offset = 1
        for window in sorted(self.windows.values(), key=lambda w: w.z_index):
            if window.state == WindowState.MINIMIZED:
                button_text = f"[{window.title[:15]}]"
            else:
                button_text = f" {window.title[:15]} "
            
            if x_offset + len(button_text) < self.screen_width - 10:
                for i, char in enumerate(button_text):
                    if taskbar_y + 1 < len(screen) and x_offset + i < len(screen[taskbar_y + 1]):
                        screen[taskbar_y + 1][x_offset + i] = char
                x_offset += len(button_text) + 1
        
        # System info
        info_text = f"PyOS | Windows: {len(self.windows)}"
        info_x = self.screen_width - len(info_text) - 1
        if taskbar_y + 1 < len(screen):
            for i, char in enumerate(info_text):
                if info_x + i < len(screen[taskbar_y + 1]):
                    screen[taskbar_y + 1][info_x + i] = char
    
    def get_window(self, window_id: int) -> Optional[Window]:
        """Get window by ID"""
        return self.windows.get(window_id)
    
    def get_focused_window(self) -> Optional[Window]:
        """Get currently focused window"""
        if self.focused_window_id:
            return self.windows.get(self.focused_window_id)
        return None
    
    def get_windows(self) -> List[Window]:
        """Get all windows"""
        return list(self.windows.values())

