# PyOS Quick Start Guide

## Installation

1. **Install Python 3.7+** (if not already installed)

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

Note: `psutil` is optional but recommended for full system information features.

## Running PyOS

### Option 1: Direct execution
```bash
python os_main.py
```

### Option 2: Using start script
```bash
python start.py
```

### Option 3: Test first
```bash
python test_os.py
```

## Basic Usage

Once PyOS starts, you'll see a command prompt: `PyOS>`

### Available Commands

| Command | Description |
|---------|-------------|
| `browser` or `web` | Launch the web browser |
| `editor [file]` | Launch text editor (optionally open file) |
| `calculator` or `calc` | Launch calculator |
| `filemanager` or `fm` | Launch file manager |
| `terminal` or `term` | Launch terminal |
| `ps` or `processes` | Show running processes |
| `sysinfo` or `info` | Show system information |
| `windows` | List open windows |
| `help` | Show help menu |
| `clear` or `cls` | Clear screen |
| `exit` or `quit` | Shutdown PyOS |

### Examples

```bash
PyOS> browser
PyOS> editor myfile.txt
PyOS> calculator
PyOS> ps
PyOS> sysinfo
PyOS> help
PyOS> exit
```

## System Features

### Kernel Features
- Process creation and management
- Memory allocation and paging
- System call interface (21+ system calls)
- Process scheduling (priority-based)
- Environment variables

### File System
- Virtual file system
- Directory operations (mkdir, rmdir, list)
- File operations (create, read, write, delete)
- File permissions
- File descriptors

### Applications

1. **Browser**
   - HTML rendering
   - URL navigation
   - History management
   - Bookmarks

2. **Text Editor**
   - Full text editing
   - Undo/redo
   - Find/replace
   - File save/load

3. **Calculator**
   - Scientific functions
   - History
   - Memory operations

4. **File Manager**
   - File browsing
   - Navigation
   - File information

5. **Terminal**
   - Command execution
   - Built-in commands
   - Command history

### System Utilities

PyOS includes **30,096+ utility functions** covering:
- System information
- File operations
- String manipulation
- Mathematical operations
- Data structures
- Network utilities
- Time/date functions
- Compression
- Serialization
- And many more...

## Architecture

```
PyOS/
├── kernel/           # Kernel implementation
├── filesystem/       # File system
├── gui/              # Window manager
├── browser/          # Web browser
├── apps/             # Applications
├── utils/            # System utilities (30K+ functions)
└── os_main.py        # Main launcher
```

## Troubleshooting

### Import Errors
- Ensure all files are in the correct directory structure
- Run `python test_os.py` to verify setup

### Missing Dependencies
```bash
pip install psutil
```

### Windows Encoding Issues
- Use Python 3.7+ for better Unicode support
- Issues with special characters are handled in the code

## System Requirements

- Python 3.7 or higher
- Windows/Linux/macOS
- Optional: psutil library for full features

## Next Steps

1. Explore the applications (`help` command)
2. Check system information (`sysinfo`)
3. Try the browser (`browser`)
4. Create files with the editor (`editor`)
5. Browse files (`filemanager`)

Enjoy using PyOS!

