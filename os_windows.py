"""
PyOS Windows-like Interface Launcher
"""
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from gui.windows_os import main
    if __name__ == "__main__":
        main()
except ImportError as e:
    print(f"Error importing PyOS Windows interface: {e}")
    print("\nPlease ensure all dependencies are installed:")
    print("  pip install -r requirements.txt")
    print("\nNote: tkinter should come with Python.")
    sys.exit(1)
except Exception as e:
    print(f"Error starting PyOS Windows interface: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

