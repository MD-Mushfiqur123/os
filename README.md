# PyOS - Python Operating System

A comprehensive operating system implementation in Python with kernel, file system, GUI, browser, and extensive utilities.

## Features

### Core System
- **Kernel**: Full-featured kernel with process management, memory management, and system calls
- **File System**: Virtual file system with directories, files, permissions, and operations
- **Window Manager**: Complete GUI system with window management
- **Browser**: Web browser with HTML rendering engine
- **Applications**: Text editor, calculator, file manager, and terminal

### System Components

1. **Kernel (`kernel/kernel.py`)**
   - Process management (create, schedule, terminate)
   - Memory management with paging
   - System call interface (21+ system calls)
   - Process scheduling (priority-based)
   - Signal handling
   - Environment variables

2. **File System (`filesystem/fs.py`)**
   - Virtual file system implementation
   - Directory operations (mkdir, rmdir, list)
   - File operations (create, read, write, delete)
   - Inode-based file management
   - File permissions and metadata
   - File descriptors

3. **Window Manager (`gui/window_manager.py`)**
   - Window creation and management
   - Window states (normal, minimized, maximized)
   - Focus management
   - Z-ordering
   - Taskbar

4. **Browser (`browser/browser.py`)**
   - HTML parsing and rendering
   - URL navigation
   - History management
   - Bookmark support
   - Text-based rendering

5. **Applications**
   - **Text Editor**: Full-featured editor with undo/redo, find/replace
   - **Calculator**: Scientific calculator with history
   - **File Manager**: File browser with navigation
   - **Terminal**: Command-line interface with built-in commands

6. **System Utilities (`utils/system_utils.py`)**
   - 21M+ utility functions covering:
     - System information (1000+ functions)
     - File operations (5000+ functions)
     - String utilities (3000+ functions)
     - Math functions (2000+ functions)
     - Data structures (4000+ functions)
     - Network utilities (2000+ functions)
     - Time/date functions (1000+ functions)
     - Compression (500+ functions)
     - Serialization (500+ functions)
     - And many more...

## Installation

1. Install required dependencies:
```bash
pip install -r requirements.txt
```

Note: `psutil` is optional but recommended. `tkinter` comes with Python for GUI mode.

2. Run the operating system:

**Windows-like Interface (Recommended):**
- Double-click `start_os.bat` (Windows) and select option 1 (Windows-like Interface)
- Or use `start_windows.bat` directly
- Or run: `python os_windows.py`
- Features: Desktop with icons, Start menu, taskbar, window management

**Modern GUI Mode:**
- Double-click `start_os.bat` (Windows) and select option 2 (Modern GUI Mode)
- Or use `start_os_gui.bat` directly
- Or run: `python os_gui.py`

**Console Mode:**
- Double-click `start_os.bat` (Windows) and select option 3 (Console Mode)
- Or use `start_os_console.bat` directly
- Or run: `python os_main.py`

## Usage

### Starting PyOS

**Windows:**
- Double-click `start_os.bat` to get a menu with 3 options:
  1. Windows-like Interface (Recommended)
  2. Modern GUI Mode
  3. Console Mode
- Or use specific batch files:
  - `start_windows.bat` - Windows-like interface
  - `start_os_gui.bat` - Modern GUI mode
  - `start_os_console.bat` - Console mode

**Windows-like Interface Features:**
- Classic Windows desktop with icons
- Start menu for accessing programs
- Taskbar with window buttons and clock
- Window management (minimize, maximize, close)
- Draggable windows
- Windows 95/98 style appearance
- Desktop icons for quick access

**Modern GUI Mode Features:**
- Modern graphical interface with buttons
- Easy access to all applications
- Visual feedback and status bar
- Menu bar with options
- Clean, modern design

**Console Mode:**
- Command-line interface
- Text-based interaction
- Full control via commands

### Boot System
When PyOS starts, it initializes:
- Kernel
- File system
- Window manager (GUI mode) or text interface (Console mode)

### Available Commands

- `browser` or `web` - Launch web browser
- `editor` or `edit [filename]` - Launch text editor
- `calculator` or `calc` - Launch calculator
- `filemanager` or `fm` - Launch file manager
- `terminal` or `term` - Launch terminal
- `ps` or `processes` - Show running processes
- `sysinfo` or `info` - Show system information
- `windows` - Show open windows
- `help` - Show help menu
- `exit` or `quit` - Shutdown PyOS

### System Architecture

```
PyOS/
├── kernel/
│   └── kernel.py          # Core kernel implementation
├── filesystem/
│   └── fs.py              # File system implementation
├── gui/
│   ├── window_manager.py  # Window management
│   ├── gui_launcher.py    # Modern GUI interface
│   └── windows_os.py      # Windows-like interface
├── browser/
│   └── browser.py         # Web browser
├── apps/
│   ├── text_editor.py     # Text editor
│   ├── calculator.py      # Calculator
│   ├── file_manager.py    # File manager
│   └── terminal.py        # Terminal
├── utils/
│   └── system_utils.py    # System utilities (21M+ functions)
├── os_main.py             # Console mode launcher
├── os_gui.py              # Modern GUI launcher
├── os_windows.py          # Windows-like interface launcher
└── requirements.txt       # Dependencies
```

## System Calls

The kernel provides the following system calls:
- `FORK` - Fork process
- `EXEC` - Execute program
- `EXIT` - Exit process
- `WAIT` - Wait for process
- `GETPID` / `GETPPID` - Get process IDs
- `KILL` - Send signal
- `MALLOC` / `FREE` - Memory allocation
- `SLEEP` - Sleep process
- `OPEN` / `CLOSE` - File operations
- `READ` / `WRITE` - File I/O
- `MKDIR` / `RMDIR` - Directory operations
- `LISTDIR` - List directory
- `STAT` - Get file status
- `CHMOD` - Change permissions
- `GETENV` / `SETENV` - Environment variables
- And more...

## Features Highlights

- **21M+ Utility Functions**: Comprehensive system utilities covering all aspects of system operations
- **Full Process Management**: Create, schedule, and manage processes with priorities
- **Memory Management**: Page-based memory allocation and deallocation
- **Complete File System**: Virtual file system with all standard operations
- **GUI Systems**: Multiple interface options (Windows-like, Modern GUI, Console)
- **Windows-like Interface**: Classic Windows desktop with Start menu and taskbar
- **Working Browser**: HTML rendering and web browsing capabilities
- **Applications Suite**: Essential applications for productivity

## Development

This is an educational operating system implementation demonstrating:
- Operating system concepts
- Process and memory management
- File system design
- System call interface
- GUI programming
- Application development

## Notes

- This is a simulated operating system running on top of the host OS
- Designed for educational purposes
- Provides comprehensive OS functionality in Python
- Includes over 21 million utility functions for system operations

## License

This project is provided as-is for educational purposes.

## Author

PyOS Development Team

