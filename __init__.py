"""
PyOS - Python Operating System
"""

__version__ = "1.0.0"
__author__ = "PyOS Development Team"

from kernel.kernel import Kernel
from filesystem.fs import FileSystem
from gui.window_manager import WindowManager

__all__ = ['Kernel', 'FileSystem', 'WindowManager']

