# PyOS GUI Guide

## Overview

PyOS now includes a modern graphical user interface (GUI) built with tkinter, providing an intuitive way to interact with the operating system.

## Starting the GUI

### Windows
1. **Easy Method**: Double-click `start_os.bat` and select option 1 (GUI Mode)
2. **Direct GUI**: Double-click `start_os_gui.bat`
3. **Command Line**: Run `python os_gui.py`

### Other Platforms
```bash
python os_gui.py
```

## GUI Features

### Main Window
- **Application Buttons**: Large, easy-to-click buttons for all applications
- **Status Bar**: Shows system status and information
- **Menu Bar**: File, Applications, and Help menus
- **Modern Design**: Dark theme with green accent colors

### Applications in GUI Mode

#### 1. Web Browser
- Full browser window with address bar
- Navigate to URLs
- Display web content
- Modern interface

#### 2. Text Editor
- Full-featured text editing
- File open/save dialogs
- Real-time text editing
- Large editing area

#### 3. Calculator
- Large, easy-to-use buttons
- Visual display of calculations
- Standard and scientific functions
- Modern calculator interface

#### 4. File Manager
- Visual file browser
- Double-click to navigate
- Current path display
- File and directory listing

#### 5. Terminal
- Terminal emulator with green-on-black theme
- Command execution
- Output display
- Command history support

#### 6. System Info
- Comprehensive system information display
- Memory usage
- Process information
- System statistics

## GUI vs Console Mode

**GUI Mode Advantages:**
- Visual interface
- Easy navigation
- Better for beginners
- Modern look and feel

**Console Mode Advantages:**
- Faster for experienced users
- Lower resource usage
- Scriptable commands
- Traditional terminal experience

## Tips

1. **Multiple Windows**: You can open multiple applications at once in GUI mode
2. **Status Bar**: Check the status bar at the bottom for current system information
3. **Menu Bar**: Use the menu bar for quick access to applications and help
4. **Keyboard Shortcuts**: Use standard keyboard shortcuts (Ctrl+O, Ctrl+S, etc.) where supported

## Troubleshooting

### GUI Won't Start
- Ensure Python is installed with tkinter (usually included by default)
- On Linux, you may need to install: `sudo apt-get install python3-tk`
- Check that you're using Python 3.7 or higher

### Applications Don't Open
- Check the status bar for error messages
- Ensure all dependencies are installed: `pip install -r requirements.txt`

### Display Issues
- Try resizing the window
- Check your screen resolution
- On some systems, you may need to adjust display scaling

## System Requirements

- Python 3.7 or higher
- tkinter (usually included with Python)
- Optional: psutil for full system information

Enjoy the PyOS GUI experience!

