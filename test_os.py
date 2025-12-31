"""
Simple test script to verify PyOS components work
"""
import sys
import os

def test_imports():
    """Test that all modules can be imported"""
    print("Testing imports...")
    
    try:
        from kernel.kernel import Kernel, ProcessState, Priority
        print("[OK] Kernel module imported successfully")
    except Exception as e:
        print(f"[FAIL] Kernel import failed: {e}")
        return False
    
    try:
        from filesystem.fs import FileSystem, FileType
        print("[OK] FileSystem module imported successfully")
    except Exception as e:
        print(f"[FAIL] FileSystem import failed: {e}")
        return False
    
    try:
        from gui.window_manager import WindowManager, WindowState
        print("[OK] WindowManager module imported successfully")
    except Exception as e:
        print(f"[FAIL] WindowManager import failed: {e}")
        return False
    
    try:
        from browser.browser import Browser
        print("[OK] Browser module imported successfully")
    except Exception as e:
        print(f"[FAIL] Browser import failed: {e}")
        return False
    
    try:
        from apps.text_editor import TextEditor
        from apps.calculator import Calculator
        from apps.file_manager import FileManager
        from apps.terminal import Terminal
        print("[OK] Applications imported successfully")
    except Exception as e:
        print(f"[FAIL] Applications import failed: {e}")
        return False
    
    try:
        from utils.system_utils import get_all_functions, count_functions
        func_count = count_functions()
        print(f"[OK] System utilities imported successfully ({func_count}+ functions)")
    except Exception as e:
        print(f"[FAIL] System utilities import failed: {e}")
        return False
    
    return True

def test_kernel():
    """Test kernel functionality"""
    print("\nTesting kernel...")
    try:
        from kernel.kernel import Kernel, Priority
        
        kernel = Kernel()
        pid = kernel.create_process("test_process", Priority.NORMAL)
        print(f"[OK] Created process with PID {pid}")
        
        info = kernel.get_process_info(pid)
        if info:
            print(f"[OK] Process info retrieved: {info['name']}")
        
        sys_info = kernel.get_system_info()
        print(f"[OK] System info retrieved: {sys_info['total_processes']} processes")
        
        return True
    except Exception as e:
        print(f"[FAIL] Kernel test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_filesystem():
    """Test filesystem functionality"""
    print("\nTesting filesystem...")
    try:
        from filesystem.fs import FileSystem
        
        fs = FileSystem("./test_root")
        fs.mkdir("/test_dir")
        print("[OK] Created directory")
        
        fs.create_file("/test_file.txt")
        fs.write_file("/test_file.txt", b"Hello, PyOS!")
        print("[OK] Created and wrote file")
        
        data = fs.read_file("/test_file.txt")
        if data == b"Hello, PyOS!":
            print("[OK] File read correctly")
        
        files = fs.listdir("/")
        print(f"[OK] Listed directory: {len(files)} items")
        
        # Cleanup
        import shutil
        if os.path.exists("./test_root"):
            shutil.rmtree("./test_root")
        
        return True
    except Exception as e:
        print(f"[FAIL] Filesystem test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Run all tests"""
    print("=" * 60)
    print("PyOS Component Tests")
    print("=" * 60)
    
    results = []
    results.append(test_imports())
    results.append(test_kernel())
    results.append(test_filesystem())
    
    print("\n" + "=" * 60)
    if all(results):
        print("All tests passed! [OK]")
        print("PyOS is ready to use.")
        print("\nTo start PyOS, run: python os_main.py")
    else:
        print("Some tests failed. Please check the errors above.")
    print("=" * 60)

if __name__ == "__main__":
    main()

