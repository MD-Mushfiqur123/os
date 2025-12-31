# PyOS Windows-like Interface Guide

## Overview

PyOS now includes a Windows-like interface that mimics the classic Windows 95/98 desktop environment, complete with desktop icons, Start menu, taskbar, and window management.

## Features

### Desktop
- **Desktop Background**: Classic Windows teal background (#008080)
- **Desktop Icons**: 
  - My Computer
  - Recycle Bin
  - Browser
  - Text Editor
  - Calculator
  - File Manager
  - Terminal
- **Icon Interaction**: Click icons to launch applications

### Start Menu
- **Access**: Click the "Start" button on the taskbar
- **Programs**: Quick access to all applications
- **Shut Down**: Shutdown option at the bottom
- **Classic Style**: Windows 95/98 style appearance

### Taskbar
- **Start Button**: Opens/closes Start menu
- **Window Buttons**: Shows buttons for all open windows
- **Active Window**: Currently focused window button appears pressed
- **Clock**: System time display on the right
- **Click to Focus**: Click window buttons to bring windows to front

### Windows
Each application opens in its own window with:

**Title Bar:**
- Window title
- Minimize button (_)
- Maximize/Restore button (□)
- Close button (×)

**Features:**
- **Draggable**: Click and drag title bar to move windows
- **Minimize**: Click minimize button to minimize to taskbar
- **Maximize**: Click maximize button to fill screen
- **Close**: Click close button or use × to close window
- **Focus**: Click window to bring it to front
- **Menu Bar**: Standard menu bar below title bar

### Applications

All applications work in windows:

1. **Browser**: Web browser with address bar
2. **Text Editor**: Full text editor with file operations
3. **Calculator**: Functional calculator with buttons
4. **File Manager**: File browser with navigation
5. **Terminal**: Command-line terminal
6. **My Computer**: System information
7. **System Info**: Detailed system statistics

## Usage

### Starting the Interface

**Windows:**
```batch
start_windows.bat
```

**Command Line:**
```bash
python os_windows.py
```

### Basic Operations

1. **Launch Application**: 
   - Double-click desktop icon, OR
   - Click Start button → Select program

2. **Manage Windows**:
   - Minimize: Click _ button
   - Maximize: Click □ button
   - Close: Click × button
   - Move: Drag title bar
   - Switch: Click window button on taskbar

3. **Start Menu**:
   - Open: Click Start button
   - Close: Click Start button again or click outside

4. **Shutdown**:
   - Start → Shut Down...
   - Confirm shutdown dialog

## Tips

1. **Multiple Windows**: Open multiple applications simultaneously
2. **Taskbar**: All open windows appear as buttons on taskbar
3. **Window Focus**: Click anywhere on a window to bring it to front
4. **Desktop**: Right-clicking desktop (future feature) for context menu
5. **Keyboard Shortcuts**: Standard Windows shortcuts work where supported

## Appearance

The interface uses classic Windows styling:
- Colors: Windows 95/98 color scheme
- Fonts: MS Sans Serif (system default)
- Buttons: Raised/sunken 3D effect
- Windows: Classic window chrome
- Taskbar: Gray bar with raised effect

## Comparison with Real Windows

### Similarities
- Desktop with icons
- Start menu
- Taskbar with window buttons
- Window controls (minimize, maximize, close)
- Draggable windows
- Classic appearance

### Differences
- Runs on top of your existing OS
- Simplified window management
- Educational/prototype implementation
- Some Windows features not implemented (yet)

## Future Enhancements

Potential additions:
- Right-click context menus
- Desktop wallpaper options
- Window resizing
- Multiple desktops
- System tray icons
- More Windows-like behaviors
- Keyboard shortcuts
- Window animations

Enjoy the classic Windows experience with PyOS!

