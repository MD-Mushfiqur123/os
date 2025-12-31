"""
PyOS Kernel - Core Operating System Kernel
A comprehensive kernel implementation with process management, memory management,
and system call interface.
"""
import threading
import time
import queue
import uuid
from typing import Dict, List, Optional, Callable, Any
from enum import Enum
from dataclasses import dataclass
from collections import defaultdict

class ProcessState(Enum):
    READY = "ready"
    RUNNING = "running"
    BLOCKED = "blocked"
    TERMINATED = "terminated"
    WAITING = "waiting"

class Priority(Enum):
    LOW = 1
    NORMAL = 2
    HIGH = 3
    CRITICAL = 4

@dataclass
class Process:
    pid: int
    name: str
    state: ProcessState
    priority: Priority
    memory_usage: int
    cpu_time: float
    created_at: float
    parent_pid: Optional[int]
    threads: List[int]
    resources: Dict[str, Any]

class MemoryBlock:
    def __init__(self, start: int, size: int, pid: Optional[int] = None):
        self.start = start
        self.size = size
        self.pid = pid
        self.allocated = pid is not None
        
class SystemCall(Enum):
    FORK = "fork"
    EXEC = "exec"
    EXIT = "exit"
    WAIT = "wait"
    READ = "read"
    WRITE = "write"
    OPEN = "open"
    CLOSE = "close"
    MALLOC = "malloc"
    FREE = "free"
    GETPID = "getpid"
    GETPPID = "getppid"
    KILL = "kill"
    SIGNAL = "signal"
    SLEEP = "sleep"
    TIME = "time"
    GETENV = "getenv"
    SETENV = "setenv"
    MKDIR = "mkdir"
    RMDIR = "rmdir"
    LISTDIR = "listdir"
    CHMOD = "chmod"
    STAT = "stat"

class Kernel:
    def __init__(self):
        self.processes: Dict[int, Process] = {}
        self.process_counter = 1
        self.current_pid = 0
        self.ready_queue = queue.PriorityQueue()
        self.blocked_queue = queue.Queue()
        self.memory_pages: List[MemoryBlock] = []
        self.total_memory = 1024 * 1024 * 1024  # 1GB
        self.free_memory = self.total_memory
        self.page_size = 4096
        self.scheduler_running = False
        self.system_calls: Dict[SystemCall, Callable] = {}
        self.environment: Dict[str, str] = {
            'PATH': '/bin:/usr/bin:/usr/local/bin',
            'HOME': '/home/user',
            'SHELL': '/bin/sh',
            'USER': 'user',
            'OS': 'PyOS'
        }
        self.file_descriptors: Dict[int, Any] = {}
        self.fd_counter = 3  # 0, 1, 2 reserved for stdin, stdout, stderr
        self.signal_handlers: Dict[int, Dict[int, Callable]] = defaultdict(dict)
        self.locks = {}
        self.mutex = threading.Lock()
        self._register_system_calls()
        self._initialize_memory()
        
    def _initialize_memory(self):
        """Initialize memory management with pages"""
        num_pages = self.total_memory // self.page_size
        for i in range(num_pages):
            start = i * self.page_size
            self.memory_pages.append(MemoryBlock(start, self.page_size))
    
    def _register_system_calls(self):
        """Register all system call handlers"""
        self.system_calls[SystemCall.FORK] = self._sys_fork
        self.system_calls[SystemCall.EXEC] = self._sys_exec
        self.system_calls[SystemCall.EXIT] = self._sys_exit
        self.system_calls[SystemCall.WAIT] = self._sys_wait
        self.system_calls[SystemCall.GETPID] = self._sys_getpid
        self.system_calls[SystemCall.GETPPID] = self._sys_getppid
        self.system_calls[SystemCall.KILL] = self._sys_kill
        self.system_calls[SystemCall.MALLOC] = self._sys_malloc
        self.system_calls[SystemCall.FREE] = self._sys_free
        self.system_calls[SystemCall.SLEEP] = self._sys_sleep
        self.system_calls[SystemCall.TIME] = self._sys_time
        self.system_calls[SystemCall.GETENV] = self._sys_getenv
        self.system_calls[SystemCall.SETENV] = self._sys_setenv
        self.system_calls[SystemCall.MKDIR] = self._sys_mkdir
        self.system_calls[SystemCall.RMDIR] = self._sys_rmdir
        self.system_calls[SystemCall.LISTDIR] = self._sys_listdir
        self.system_calls[SystemCall.OPEN] = self._sys_open
        self.system_calls[SystemCall.CLOSE] = self._sys_close
        self.system_calls[SystemCall.READ] = self._sys_read
        self.system_calls[SystemCall.WRITE] = self._sys_write
        self.system_calls[SystemCall.STAT] = self._sys_stat
        self.system_calls[SystemCall.CHMOD] = self._sys_chmod
    
    def syscall(self, call: SystemCall, *args, **kwargs) -> Any:
        """Execute a system call"""
        if call in self.system_calls:
            return self.system_calls[call](*args, **kwargs)
        raise NotImplementedError(f"System call {call} not implemented")
    
    def create_process(self, name: str, priority: Priority = Priority.NORMAL, 
                      parent_pid: Optional[int] = None) -> int:
        """Create a new process"""
        with self.mutex:
            pid = self.process_counter
            self.process_counter += 1
            
            process = Process(
                pid=pid,
                name=name,
                state=ProcessState.READY,
                priority=priority.value,
                memory_usage=0,
                cpu_time=0.0,
                created_at=time.time(),
                parent_pid=parent_pid,
                threads=[],
                resources={}
            )
            
            self.processes[pid] = process
            self.ready_queue.put((priority.value, time.time(), pid))
            return pid
    
    def _sys_fork(self, pid: int) -> int:
        """Fork a process"""
        if pid not in self.processes:
            return -1
        parent = self.processes[pid]
        child_pid = self.create_process(
            f"{parent.name}_child",
            Priority(parent.priority),
            pid
        )
        return child_pid
    
    def _sys_exec(self, pid: int, program: str, args: List[str]) -> bool:
        """Execute a program"""
        if pid not in self.processes:
            return False
        process = self.processes[pid]
        process.name = program
        process.resources['program'] = program
        process.resources['args'] = args
        return True
    
    def _sys_exit(self, pid: int, exit_code: int) -> None:
        """Terminate a process"""
        if pid in self.processes:
            process = self.processes[pid]
            process.state = ProcessState.TERMINATED
            self._sys_free_memory(pid)
            # Clean up resources
            for fd in list(process.resources.get('fds', [])):
                self._sys_close(pid, fd)
    
    def _sys_wait(self, pid: int, child_pid: int) -> int:
        """Wait for child process"""
        if child_pid in self.processes:
            child = self.processes[child_pid]
            if child.state == ProcessState.TERMINATED:
                return 0
            child.state = ProcessState.WAITING
        return -1
    
    def _sys_getpid(self, pid: int) -> int:
        """Get process ID"""
        return pid if pid in self.processes else -1
    
    def _sys_getppid(self, pid: int) -> int:
        """Get parent process ID"""
        if pid in self.processes:
            return self.processes[pid].parent_pid or -1
        return -1
    
    def _sys_kill(self, pid: int, target_pid: int, signal: int) -> bool:
        """Send signal to process"""
        if target_pid in self.processes:
            process = self.processes[target_pid]
            if signal in self.signal_handlers[target_pid]:
                handler = self.signal_handlers[target_pid][signal]
                handler()
            elif signal == 9:  # SIGKILL
                self._sys_exit(target_pid, 1)
            return True
        return False
    
    def _sys_malloc(self, pid: int, size: int) -> Optional[int]:
        """Allocate memory"""
        if size > self.free_memory:
            return None
        
        pages_needed = (size + self.page_size - 1) // self.page_size
        allocated_pages = []
        
        for block in self.memory_pages:
            if not block.allocated and len(allocated_pages) < pages_needed:
                block.allocated = True
                block.pid = pid
                allocated_pages.append(block.start)
                self.free_memory -= self.page_size
        
        if len(allocated_pages) == pages_needed:
            if pid in self.processes:
                self.processes[pid].memory_usage += pages_needed * self.page_size
            return allocated_pages[0] if allocated_pages else None
        return None
    
    def _sys_free(self, pid: int, address: int) -> bool:
        """Free memory"""
        freed = False
        for block in self.memory_pages:
            if block.start == address and block.pid == pid:
                block.allocated = False
                block.pid = None
                self.free_memory += self.page_size
                if pid in self.processes:
                    self.processes[pid].memory_usage -= self.page_size
                freed = True
                break
        return freed
    
    def _sys_free_memory(self, pid: int) -> None:
        """Free all memory for a process"""
        for block in self.memory_pages:
            if block.pid == pid:
                block.allocated = False
                block.pid = None
                self.free_memory += self.page_size
    
    def _sys_sleep(self, pid: int, seconds: float) -> None:
        """Sleep process"""
        if pid in self.processes:
            process = self.processes[pid]
            process.state = ProcessState.BLOCKED
            process.resources['sleep_until'] = time.time() + seconds
    
    def _sys_time(self, pid: int) -> float:
        """Get system time"""
        return time.time()
    
    def _sys_getenv(self, pid: int, key: str) -> Optional[str]:
        """Get environment variable"""
        return self.environment.get(key)
    
    def _sys_setenv(self, pid: int, key: str, value: str) -> bool:
        """Set environment variable"""
        self.environment[key] = value
        return True
    
    def _sys_mkdir(self, pid: int, path: str) -> bool:
        """Create directory (delegated to filesystem)"""
        return True
    
    def _sys_rmdir(self, pid: int, path: str) -> bool:
        """Remove directory"""
        return True
    
    def _sys_listdir(self, pid: int, path: str) -> List[str]:
        """List directory"""
        return []
    
    def _sys_open(self, pid: int, path: str, mode: str) -> int:
        """Open file"""
        fd = self.fd_counter
        self.fd_counter += 1
        self.file_descriptors[fd] = {
            'path': path,
            'mode': mode,
            'pid': pid,
            'position': 0
        }
        if pid in self.processes:
            if 'fds' not in self.processes[pid].resources:
                self.processes[pid].resources['fds'] = []
            self.processes[pid].resources['fds'].append(fd)
        return fd
    
    def _sys_close(self, pid: int, fd: int) -> bool:
        """Close file"""
        if fd in self.file_descriptors:
            del self.file_descriptors[fd]
            if pid in self.processes and 'fds' in self.processes[pid].resources:
                if fd in self.processes[pid].resources['fds']:
                    self.processes[pid].resources['fds'].remove(fd)
            return True
        return False
    
    def _sys_read(self, pid: int, fd: int, size: int) -> bytes:
        """Read from file"""
        if fd in self.file_descriptors:
            # In real implementation, would read from actual file
            return b''
        return b''
    
    def _sys_write(self, pid: int, fd: int, data: bytes) -> int:
        """Write to file"""
        if fd in self.file_descriptors:
            # In real implementation, would write to actual file
            return len(data)
        return -1
    
    def _sys_stat(self, pid: int, path: str) -> Optional[Dict]:
        """Get file status"""
        return None
    
    def _sys_chmod(self, pid: int, path: str, mode: int) -> bool:
        """Change file mode"""
        return True
    
    def schedule(self) -> Optional[int]:
        """CPU Scheduler - Round robin with priority"""
        # Check for processes that should wake up
        current_time = time.time()
        for pid, process in list(self.processes.items()):
            if process.state == ProcessState.BLOCKED:
                sleep_until = process.resources.get('sleep_until')
                if sleep_until and current_time >= sleep_until:
                    process.state = ProcessState.READY
                    process.resources.pop('sleep_until', None)
                    self.ready_queue.put((process.priority, time.time(), pid))
        
        # Get next process from ready queue
        if not self.ready_queue.empty():
            _, _, pid = self.ready_queue.get()
            if pid in self.processes:
                process = self.processes[pid]
                if process.state == ProcessState.READY:
                    process.state = ProcessState.RUNNING
                    return pid
        return None
    
    def get_process_info(self, pid: int) -> Optional[Dict]:
        """Get process information"""
        if pid in self.processes:
            p = self.processes[pid]
            return {
                'pid': p.pid,
                'name': p.name,
                'state': p.state.value,
                'priority': p.priority,
                'memory': p.memory_usage,
                'cpu_time': p.cpu_time,
                'parent': p.parent_pid
            }
        return None
    
    def get_system_info(self) -> Dict:
        """Get system information"""
        total_processes = len(self.processes)
        running = sum(1 for p in self.processes.values() if p.state == ProcessState.RUNNING)
        ready = sum(1 for p in self.processes.values() if p.state == ProcessState.READY)
        blocked = sum(1 for p in self.processes.values() if p.state == ProcessState.BLOCKED)
        
        return {
            'total_memory': self.total_memory,
            'free_memory': self.free_memory,
            'used_memory': self.total_memory - self.free_memory,
            'total_processes': total_processes,
            'running_processes': running,
            'ready_processes': ready,
            'blocked_processes': blocked,
            'uptime': time.time()
        }
    
    def shutdown(self):
        """Shutdown kernel"""
        self.scheduler_running = False
        for pid in list(self.processes.keys()):
            self._sys_exit(pid, 0)

