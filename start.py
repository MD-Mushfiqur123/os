#!/usr/bin/env python3
"""
Quick start script for PyOS
"""
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from os_main import main
    if __name__ == "__main__":
        main()
except ImportError as e:
    print(f"Error importing PyOS: {e}")
    print("\nPlease ensure all dependencies are installed:")
    print("  pip install -r requirements.txt")
    sys.exit(1)
except Exception as e:
    print(f"Error starting PyOS: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

