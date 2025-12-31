"""
PyOS File System - Virtual File System Implementation
Handles directories, files, permissions, and file operations.
"""
import os
import json
import time
from typing import Dict, List, Optional, Any
from enum import Enum
from dataclasses import dataclass, asdict
from pathlib import Path

class FileType(Enum):
    REGULAR = "file"
    DIRECTORY = "directory"
    SYMLINK = "symlink"
    BLOCK_DEVICE = "block_device"
    CHARACTER_DEVICE = "char_device"
    FIFO = "fifo"
    SOCKET = "socket"

class Permission(Enum):
    READ = 4
    WRITE = 2
    EXECUTE = 1

@dataclass
class Inode:
    inode_num: int
    file_type: FileType
    size: int
    permissions: int  # Octal permissions (e.g., 0755)
    owner: str
    group: str
    created_at: float
    modified_at: float
    accessed_at: float
    link_count: int
    blocks: List[int]
    data: Optional[bytes] = None
    target: Optional[str] = None  # For symlinks
    
    def __post_init__(self):
        if self.data is None and self.file_type == FileType.REGULAR:
            self.data = b''

class FileSystem:
    def __init__(self, root_path: str = "./pyos_root"):
        self.root_path = Path(root_path)
        self.root_path.mkdir(exist_ok=True)
        self.inodes: Dict[int, Inode] = {}
        self.inode_counter = 1
        self.directory_tree: Dict[str, Dict[str, int]] = {}  # path -> {filename: inode}
        self.open_files: Dict[int, Dict] = {}  # fd -> file info
        self.fd_counter = 3
        self.current_user = "user"
        self.current_group = "users"
        self._initialize_root()
    
    def _initialize_root(self):
        """Initialize root directory"""
        root_inode = Inode(
            inode_num=1,
            file_type=FileType.DIRECTORY,
            size=0,
            permissions=0o755,
            owner="root",
            group="root",
            created_at=time.time(),
            modified_at=time.time(),
            accessed_at=time.time(),
            link_count=2,
            blocks=[]
        )
        self.inodes[1] = root_inode
        self.directory_tree["/"] = {
            ".": 1,
            "..": 1
        }
        self.inode_counter = 2
        
        # Create standard directories
        self.mkdir("/bin")
        self.mkdir("/usr")
        self.mkdir("/usr/bin")
        self.mkdir("/usr/local")
        self.mkdir("/home")
        self.mkdir("/home/user")
        self.mkdir("/tmp")
        self.mkdir("/var")
        self.mkdir("/etc")
        self.mkdir("/dev")
        self.mkdir("/proc")
        self.mkdir("/sys")
        self.mkdir("/opt")
    
    def _get_inode(self, path: str) -> Optional[Inode]:
        """Get inode for path"""
        path = self._normalize_path(path)
        if path == "/":
            return self.inodes[1]
        
        parts = path.strip("/").split("/")
        current_dir = self.directory_tree.get("/", {})
        
        for i, part in enumerate(parts):
            if part in current_dir:
                inode_num = current_dir[part]
                if i == len(parts) - 1:
                    return self.inodes.get(inode_num)
                inode = self.inodes.get(inode_num)
                if inode and inode.file_type == FileType.DIRECTORY:
                    dir_path = "/" + "/".join(parts[:i+1])
                    current_dir = self.directory_tree.get(dir_path, {})
                else:
                    return None
            else:
                return None
        return None
    
    def _normalize_path(self, path: str) -> str:
        """Normalize file path"""
        if not path.startswith("/"):
            path = "/" + path
        parts = []
        for part in path.split("/"):
            if part == "" or part == ".":
                continue
            elif part == "..":
                if parts:
                    parts.pop()
            else:
                parts.append(part)
        return "/" + "/".join(parts)
    
    def mkdir(self, path: str, mode: int = 0o755) -> bool:
        """Create directory"""
        path = self._normalize_path(path)
        if self._get_inode(path) is not None:
            return False
        
        parent_path = "/" + "/".join(path.strip("/").split("/")[:-1])
        if parent_path == "":
            parent_path = "/"
        
        parent_inode = self._get_inode(parent_path)
        if parent_inode is None or parent_inode.file_type != FileType.DIRECTORY:
            return False
        
        inode_num = self.inode_counter
        self.inode_counter += 1
        
        new_inode = Inode(
            inode_num=inode_num,
            file_type=FileType.DIRECTORY,
            size=0,
            permissions=mode,
            owner=self.current_user,
            group=self.current_group,
            created_at=time.time(),
            modified_at=time.time(),
            accessed_at=time.time(),
            link_count=2,
            blocks=[]
        )
        
        self.inodes[inode_num] = new_inode
        dir_name = path.split("/")[-1]
        
        if path not in self.directory_tree:
            self.directory_tree[path] = {
                ".": inode_num,
                "..": parent_inode.inode_num
            }
        
        parent_dir = self.directory_tree.get(parent_path, {})
        parent_dir[dir_name] = inode_num
        self.directory_tree[parent_path] = parent_dir
        
        return True
    
    def rmdir(self, path: str) -> bool:
        """Remove directory"""
        path = self._normalize_path(path)
        inode = self._get_inode(path)
        if inode is None or inode.file_type != FileType.DIRECTORY:
            return False
        
        if path in self.directory_tree:
            dir_contents = self.directory_tree[path]
            if len(dir_contents) > 2:  # Has entries besides . and ..
                return False
            
            parent_path = "/" + "/".join(path.strip("/").split("/")[:-1])
            if parent_path == "":
                parent_path = "/"
            
            dir_name = path.split("/")[-1]
            parent_dir = self.directory_tree.get(parent_path, {})
            if dir_name in parent_dir:
                del parent_dir[dir_name]
                self.directory_tree[parent_path] = parent_dir
            
            del self.directory_tree[path]
            del self.inodes[inode.inode_num]
            return True
        return False
    
    def create_file(self, path: str, mode: int = 0o644) -> bool:
        """Create a new file"""
        path = self._normalize_path(path)
        if self._get_inode(path) is not None:
            return False
        
        parent_path = "/" + "/".join(path.strip("/").split("/")[:-1])
        if parent_path == "":
            parent_path = "/"
        
        parent_inode = self._get_inode(parent_path)
        if parent_inode is None or parent_inode.file_type != FileType.DIRECTORY:
            return False
        
        inode_num = self.inode_counter
        self.inode_counter += 1
        
        new_inode = Inode(
            inode_num=inode_num,
            file_type=FileType.REGULAR,
            size=0,
            permissions=mode,
            owner=self.current_user,
            group=self.current_group,
            created_at=time.time(),
            modified_at=time.time(),
            accessed_at=time.time(),
            link_count=1,
            blocks=[],
            data=b''
        )
        
        self.inodes[inode_num] = new_inode
        file_name = path.split("/")[-1]
        
        parent_dir = self.directory_tree.get(parent_path, {})
        parent_dir[file_name] = inode_num
        self.directory_tree[parent_path] = parent_dir
        
        return True
    
    def remove_file(self, path: str) -> bool:
        """Remove a file"""
        path = self._normalize_path(path)
        inode = self._get_inode(path)
        if inode is None or inode.file_type != FileType.REGULAR:
            return False
        
        parent_path = "/" + "/".join(path.strip("/").split("/")[:-1])
        if parent_path == "":
            parent_path = "/"
        
        file_name = path.split("/")[-1]
        parent_dir = self.directory_tree.get(parent_path, {})
        if file_name in parent_dir:
            del parent_dir[file_name]
            self.directory_tree[parent_path] = parent_dir
        
        del self.inodes[inode.inode_num]
        return True
    
    def listdir(self, path: str = "/") -> List[str]:
        """List directory contents"""
        path = self._normalize_path(path)
        inode = self._get_inode(path)
        if inode is None or inode.file_type != FileType.DIRECTORY:
            return []
        
        if path in self.directory_tree:
            dir_contents = self.directory_tree[path]
            return [name for name in dir_contents.keys() if name not in [".", ".."]]
        return []
    
    def read_file(self, path: str) -> Optional[bytes]:
        """Read file contents"""
        path = self._normalize_path(path)
        inode = self._get_inode(path)
        if inode is None or inode.file_type != FileType.REGULAR:
            return None
        
        inode.accessed_at = time.time()
        return inode.data or b''
    
    def write_file(self, path: str, data: bytes) -> bool:
        """Write file contents"""
        path = self._normalize_path(path)
        inode = self._get_inode(path)
        if inode is None:
            if not self.create_file(path):
                return False
            inode = self._get_inode(path)
        
        if inode.file_type != FileType.REGULAR:
            return False
        
        inode.data = data
        inode.size = len(data)
        inode.modified_at = time.time()
        inode.accessed_at = time.time()
        return True
    
    def append_file(self, path: str, data: bytes) -> bool:
        """Append to file"""
        path = self._normalize_path(path)
        existing_data = self.read_file(path) or b''
        return self.write_file(path, existing_data + data)
    
    def stat(self, path: str) -> Optional[Dict]:
        """Get file status"""
        path = self._normalize_path(path)
        inode = self._get_inode(path)
        if inode is None:
            return None
        
        return {
            'inode': inode.inode_num,
            'type': inode.file_type.value,
            'size': inode.size,
            'permissions': oct(inode.permissions),
            'owner': inode.owner,
            'group': inode.group,
            'created': inode.created_at,
            'modified': inode.modified_at,
            'accessed': inode.accessed_at,
            'links': inode.link_count
        }
    
    def chmod(self, path: str, mode: int) -> bool:
        """Change file permissions"""
        path = self._normalize_path(path)
        inode = self._get_inode(path)
        if inode is None:
            return False
        inode.permissions = mode
        inode.modified_at = time.time()
        return True
    
    def chown(self, path: str, owner: str, group: str) -> bool:
        """Change file owner"""
        path = self._normalize_path(path)
        inode = self._get_inode(path)
        if inode is None:
            return False
        inode.owner = owner
        inode.group = group
        inode.modified_at = time.time()
        return True
    
    def open(self, path: str, mode: str = "r") -> int:
        """Open a file"""
        path = self._normalize_path(path)
        
        if "w" in mode or "a" in mode:
            if self._get_inode(path) is None:
                self.create_file(path)
        elif self._get_inode(path) is None:
            return -1
        
        fd = self.fd_counter
        self.fd_counter += 1
        
        self.open_files[fd] = {
            'path': path,
            'mode': mode,
            'position': 0
        }
        
        return fd
    
    def close(self, fd: int) -> bool:
        """Close a file"""
        if fd in self.open_files:
            del self.open_files[fd]
            return True
        return False
    
    def read(self, fd: int, size: int) -> bytes:
        """Read from file descriptor"""
        if fd not in self.open_files:
            return b''
        
        file_info = self.open_files[fd]
        path = file_info['path']
        position = file_info['position']
        
        inode = self._get_inode(path)
        if inode is None or inode.file_type != FileType.REGULAR:
            return b''
        
        data = inode.data or b''
        result = data[position:position + size]
        file_info['position'] = min(position + len(result), len(data))
        inode.accessed_at = time.time()
        
        return result
    
    def write(self, fd: int, data: bytes) -> int:
        """Write to file descriptor"""
        if fd not in self.open_files:
            return -1
        
        file_info = self.open_files[fd]
        mode = file_info['mode']
        
        if "w" not in mode and "a" not in mode:
            return -1
        
        path = file_info['path']
        inode = self._get_inode(path)
        if inode is None or inode.file_type != FileType.REGULAR:
            return -1
        
        current_data = inode.data or b''
        
        if "a" in mode:
            inode.data = current_data + data
        else:
            position = file_info['position']
            new_data = current_data[:position] + data + current_data[position + len(data):]
            inode.data = new_data
            file_info['position'] = position + len(data)
        
        inode.size = len(inode.data)
        inode.modified_at = time.time()
        inode.accessed_at = time.time()
        
        return len(data)
    
    def seek(self, fd: int, offset: int, whence: int = 0) -> int:
        """Seek in file"""
        if fd not in self.open_files:
            return -1
        
        file_info = self.open_files[fd]
        path = file_info['path']
        inode = self._get_inode(path)
        if inode is None:
            return -1
        
        data_size = len(inode.data or b'')
        
        if whence == 0:  # SEEK_SET
            new_position = offset
        elif whence == 1:  # SEEK_CUR
            new_position = file_info['position'] + offset
        elif whence == 2:  # SEEK_END
            new_position = data_size + offset
        else:
            return -1
        
        file_info['position'] = max(0, min(new_position, data_size))
        return file_info['position']
    
    def exists(self, path: str) -> bool:
        """Check if path exists"""
        return self._get_inode(path) is not None
    
    def is_file(self, path: str) -> bool:
        """Check if path is a file"""
        inode = self._get_inode(path)
        return inode is not None and inode.file_type == FileType.REGULAR
    
    def is_dir(self, path: str) -> bool:
        """Check if path is a directory"""
        inode = self._get_inode(path)
        return inode is not None and inode.file_type == FileType.DIRECTORY
    
    def get_size(self, path: str) -> int:
        """Get file size"""
        inode = self._get_inode(path)
        return inode.size if inode else 0
    
    def rename(self, old_path: str, new_path: str) -> bool:
        """Rename/move file"""
        old_path = self._normalize_path(old_path)
        new_path = self._normalize_path(new_path)
        
        inode = self._get_inode(old_path)
        if inode is None:
            return False
        
        if self._get_inode(new_path) is not None:
            return False
        
        # Remove from old location
        old_parent = "/" + "/".join(old_path.strip("/").split("/")[:-1])
        if old_parent == "":
            old_parent = "/"
        old_name = old_path.split("/")[-1]
        old_parent_dir = self.directory_tree.get(old_parent, {})
        if old_name in old_parent_dir:
            inode_num = old_parent_dir[old_name]
            del old_parent_dir[old_name]
            self.directory_tree[old_parent] = old_parent_dir
        
        # Add to new location
        new_parent = "/" + "/".join(new_path.strip("/").split("/")[:-1])
        if new_parent == "":
            new_parent = "/"
        new_name = new_path.split("/")[-1]
        new_parent_dir = self.directory_tree.get(new_parent, {})
        new_parent_dir[new_name] = inode_num
        self.directory_tree[new_parent] = new_parent_dir
        
        # If it's a directory, update its directory tree entry
        if inode.file_type == FileType.DIRECTORY and old_path in self.directory_tree:
            contents = self.directory_tree[old_path]
            del self.directory_tree[old_path]
            self.directory_tree[new_path] = contents
        
        return True

