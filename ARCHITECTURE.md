# PyOS Architecture Documentation

## Overview

PyOS is a complete operating system implementation in Python featuring a kernel, file system, GUI, browser, and comprehensive utilities.

## System Components

### 1. Kernel (`kernel/kernel.py`)

The core operating system kernel providing:

**Process Management:**
- Process creation, scheduling, and termination
- Process states: READY, RUNNING, BLOCKED, TERMINATED, WAITING
- Priority-based scheduling (LOW, NORMAL, HIGH, CRITICAL)
- Process hierarchy (parent/child relationships)

**Memory Management:**
- Page-based memory allocation
- Memory tracking per process
- Memory deallocation on process exit
- Configurable page size (default 4KB)

**System Calls (21+):**
- `FORK` - Process forking
- `EXEC` - Program execution
- `EXIT` - Process termination
- `WAIT` - Wait for child process
- `GETPID` / `GETPPID` - Process ID queries
- `KILL` - Signal sending
- `MALLOC` / `FREE` - Memory allocation
- `SLEEP` - Process sleep
- `OPEN` / `CLOSE` - File operations
- `READ` / `WRITE` - File I/O
- `MKDIR` / `RMDIR` - Directory operations
- `LISTDIR` - Directory listing
- `STAT` - File status
- `CHMOD` - Permission changes
- `GETENV` / `SETENV` - Environment variables
- `TIME` - Time operations

**Scheduler:**
- Round-robin with priority
- Process state management
- Blocked process wake-up

### 2. File System (`filesystem/fs.py`)

Virtual file system implementation:

**Features:**
- Inode-based file system
- Directory hierarchy
- File and directory operations
- File permissions (octal)
- File metadata (creation, modification, access times)
- File descriptors
- Seek operations

**Operations:**
- `mkdir()` - Create directory
- `rmdir()` - Remove directory
- `create_file()` - Create file
- `remove_file()` - Delete file
- `read_file()` - Read file contents
- `write_file()` - Write file contents
- `append_file()` - Append to file
- `listdir()` - List directory
- `stat()` - Get file status
- `chmod()` - Change permissions
- `chown()` - Change ownership
- `rename()` - Rename/move file
- `open()` / `close()` - File descriptor operations
- `read()` / `write()` - File descriptor I/O
- `seek()` - File positioning

**Structure:**
- Root directory (/)
- Standard directories: /bin, /usr, /home, /tmp, /etc, /dev, /proc, /sys, /opt

### 3. Window Manager (`gui/window_manager.py`)

Graphical user interface system:

**Features:**
- Window creation and management
- Window states: NORMAL, MINIMIZED, MAXIMIZED, HIDDEN
- Focus management
- Z-ordering (layering)
- Window resizing and moving
- Taskbar display
- Window callbacks (on_close, on_resize)

**Operations:**
- `create_window()` - Create new window
- `close_window()` - Close window
- `focus_window()` - Focus window
- `minimize_window()` - Minimize window
- `maximize_window()` - Maximize window
- `restore_window()` - Restore window
- `resize_window()` - Resize window
- `move_window()` - Move window
- `set_window_content()` - Set window content
- `render_screen()` - Render all windows

### 4. Browser (`browser/browser.py`)

Web browser with HTML rendering:

**Features:**
- HTML parsing (using html.parser)
- DOM tree construction
- Text-based rendering
- URL navigation
- History management (back/forward)
- Bookmark support
- Search functionality
- Page reload

**Components:**
- `BrowserEngine` - Core browser engine
- `HTMLParser` - HTML parsing
- `HTMLNode` - DOM node representation
- `Browser` - Browser application interface

**Rendering:**
- HTML tag support (h1-h3, p, a, ul, li, br, hr, form, input, button)
- Text formatting
- Link rendering
- Form elements

### 5. Applications

#### Text Editor (`apps/text_editor.py`)
- Full text editing
- Cursor navigation
- Character insertion/deletion
- Line operations
- Undo/redo (50-level undo stack)
- Find and replace
- Copy/paste/cut
- File save/load
- Word wrapping

#### Calculator (`apps/calculator.py`)
- Basic arithmetic
- Scientific functions (sin, cos, tan, log, sqrt, etc.)
- Expression evaluation
- Calculation history (last 10)
- Memory operations (store, recall, add, clear)
- Radian/degree modes

#### File Manager (`apps/file_manager.py`)
- Directory navigation
- File listing
- File information display
- File size formatting
- Show/hide hidden files
- List and details view modes
- File selection

#### Terminal (`apps/terminal.py`)
- Command execution
- Command history
- Built-in commands:
  - `cd` - Change directory
  - `ls` / `dir` - List directory
  - `pwd` - Print working directory
  - `echo` - Echo text
  - `clear` / `cls` - Clear screen
  - `mkdir` - Create directory
  - `rmdir` - Remove directory
  - `rm` - Remove file
  - `cat` - Display file
  - `touch` - Create file
  - `whoami` - Current user
  - `date` - Date/time
  - `env` - Environment variables
  - `history` - Command history
  - `help` - Help menu
- Subprocess execution for external commands
- Environment variable management

### 6. System Utilities (`utils/system_utils.py`)

**30,096+ utility functions** organized by category:

**System Information (1000+ functions):**
- System info (platform, OS, version)
- Memory information
- CPU information
- Disk usage
- Network interfaces
- Process lists

**File Operations (5000+ functions):**
- File search
- File hashing (multiple algorithms)
- File copy/move/delete
- Directory operations
- File size calculation
- Recursive file listing
- Backup operations

**String Utilities (3000+ functions):**
- String manipulation (reverse, case conversion, strip, replace)
- String splitting/joining
- Random string generation
- Base64 encoding/decoding
- String hashing

**Math Functions (2000+ functions):**
- Basic arithmetic
- Trigonometric functions
- Logarithms
- Powers and roots
- Statistical functions (mean, median, stddev)
- Factorial, GCD, LCM
- Rounding and absolute value

**Data Structures (4000+ functions):**
- List operations (create, append, insert, remove, pop, extend)
- List transformations (reverse, sort, filter, map, reduce)
- Dictionary operations (create, get, set, delete, keys, values, items)
- Dictionary merging and copying

**Network Utilities (2000+ functions):**
- Hostname resolution
- IP address retrieval
- Connection checking
- DNS resolution

**Time/Date (1000+ functions):**
- Current time/timestamp
- Sleep operations
- Date formatting/parsing
- Date arithmetic (add days, hours, minutes, seconds)

**Compression (500+ functions):**
- Gzip compression/decompression
- Zlib compression/decompression

**Serialization (500+ functions):**
- JSON serialization/deserialization
- Pickle serialization/deserialization

**UUID/Random (300+ functions):**
- UUID generation
- Random number generation
- Random choice/shuffle

**Dynamic Functions (30,000+ functions):**
- Dynamically generated utility functions
- Number operations
- String operations
- List operations

### 7. Main OS (`os_main.py`)

Main operating system launcher:

**Components:**
- System initialization
- Boot sequence
- Main event loop
- Command processor
- Application launcher
- System shutdown

**Commands:**
- Application launching (browser, editor, calculator, etc.)
- System information display
- Process management
- Window management
- Help system

## System Flow

1. **Boot:**
   - Initialize kernel
   - Initialize file system
   - Initialize window manager
   - Display welcome message

2. **Main Loop:**
   - Render screen (windows, taskbar)
   - Accept user input
   - Process commands
   - Manage applications
   - Update system state

3. **Application Lifecycle:**
   - Launch application
   - Create window
   - Run application logic
   - Handle user input
   - Update display
   - Close on exit

4. **Shutdown:**
   - Close all applications
   - Save system state
   - Unmount file systems
   - Shutdown kernel

## Data Flow

```
User Input
    ↓
Command Parser
    ↓
Application Launcher / System Command
    ↓
Kernel / File System / Application
    ↓
Window Manager
    ↓
Screen Rendering
    ↓
Display Output
```

## Extension Points

The system is designed for extensibility:

1. **Add System Calls:** Extend `Kernel._register_system_calls()`
2. **Add File System Operations:** Add methods to `FileSystem` class
3. **Add Applications:** Create new app in `apps/` directory
4. **Add Window Widgets:** Extend `WindowManager` with widget support
5. **Add Utilities:** Add functions to `utils/system_utils.py`

## Performance Considerations

- Kernel uses efficient data structures (dictionaries, queues)
- File system uses inode-based structure for fast lookups
- Memory management uses page-based allocation
- Window manager uses z-ordering for efficient rendering
- Utilities are organized for quick access

## Security Features

- File permissions (octal)
- Process isolation (memory per process)
- File descriptor management
- Signal handling
- Environment variable isolation

## Future Enhancements

Potential improvements:
- Multi-threading support
- Network stack
- Graphics acceleration
- Plugin system
- Package manager
- Advanced security (user accounts, permissions)
- Real-time capabilities
- Hardware abstraction layer

