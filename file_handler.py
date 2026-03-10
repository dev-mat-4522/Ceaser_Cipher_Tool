"""
File Handler for Caesar Cipher Tool
Manages file I/O and operation logging
"""

import os
from datetime import datetime
from typing import Optional, Dict, Any


class FileManager:
    """
    Handles file operations and logging for the cipher tool.
    """
    
    def __init__(self, log_dir: str = "./logs"):
        """
        Initialize file manager.
        
        Args:
            log_dir: Directory for storing operation logs
        """
        self.log_dir = log_dir
        self._ensure_log_directory()
    
    def _ensure_log_directory(self):
        """Create log directory if it doesn't exist."""
        if not os.path.exists(self.log_dir):
            os.makedirs(self.log_dir, exist_ok=True)
    
    def read_file(self, filepath: str) -> str:
        """
        Read text from a file.
        
        Args:
            filepath: Path to file to read
            
        Returns:
            File contents as string
            
        Raises:
            FileNotFoundError: If file doesn't exist
            IOError: If file cannot be read
        """
        try:
            if not os.path.exists(filepath):
                raise FileNotFoundError(f"File not found: {filepath}")
            
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            return content
        except UnicodeDecodeError:
            # Try with different encoding
            with open(filepath, 'r', encoding='latin-1') as f:
                content = f.read()
            return content
    
    def write_file(self, filepath: str, content: str) -> bool:
        """
        Write content to a file.
        
        Args:
            filepath: Path to file to write
            content: Content to write
            
        Returns:
            True if successful
            
        Raises:
            IOError: If file cannot be written
        """
        try:
            directory = os.path.dirname(filepath)
            if directory and not os.path.exists(directory):
                os.makedirs(directory, exist_ok=True)
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            
            return True
        except IOError as e:
            raise IOError(f"Failed to write file: {str(e)}")
    
    def append_to_file(self, filepath: str, content: str) -> bool:
        """
        Append content to a file.
        
        Args:
            filepath: Path to file
            content: Content to append
            
        Returns:
            True if successful
        """
        try:
            directory = os.path.dirname(filepath)
            if directory and not os.path.exists(directory):
                os.makedirs(directory, exist_ok=True)
            
            with open(filepath, 'a', encoding='utf-8') as f:
                f.write(content)
            
            return True
        except IOError as e:
            raise IOError(f"Failed to append to file: {str(e)}")
    
    def create_log(self, operation: str, params: Dict[str, Any], 
                   result: str, execution_time: float) -> bool:
        """
        Create a timestamped log entry for an operation.
        
        Args:
            operation: Type of operation (e.g., 'encrypt', 'decrypt', 'brute_force')
            params: Dictionary of operation parameters
            result: Result of the operation
            execution_time: Time taken for operation (in seconds)
            
        Returns:
            True if log was created successfully
        """
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_filename = os.path.join(self.log_dir, f"operations_{datetime.now().strftime('%Y%m%d')}.log")
        
        log_entry = self._format_log_entry(timestamp, operation, params, result, execution_time)
        
        return self.append_to_file(log_filename, log_entry + "\n" + "="*80 + "\n")
    
    @staticmethod
    def _format_log_entry(timestamp: str, operation: str, params: Dict[str, Any],
                          result: str, execution_time: float) -> str:
        """
        Format a log entry.
        
        Args:
            timestamp: Timestamp of operation
            operation: Type of operation
            params: Operation parameters
            result: Result string
            execution_time: Execution time in seconds
            
        Returns:
            Formatted log entry string
        """
        log_entry = f"[{timestamp}] Operation: {operation}\n"
        log_entry += f"Parameters:\n"
        
        for key, value in params.items():
            if isinstance(value, str) and len(value) > 100:
                log_entry += f"  {key}: {value[:100]}...\n"
            else:
                log_entry += f"  {key}: {value}\n"
        
        log_entry += f"Result (first 200 chars): {result[:200]}...\n" if len(result) > 200 else f"Result: {result}\n"
        log_entry += f"Execution Time: {execution_time:.4f} seconds\n"
        
        return log_entry
    
    def get_file_info(self, filepath: str) -> Dict[str, Any]:
        """
        Get information about a file.
        
        Args:
            filepath: Path to file
            
        Returns:
            Dictionary with file information
        """
        try:
            if not os.path.exists(filepath):
                return {"exists": False, "error": "File not found"}
            
            stat_info = os.stat(filepath)
            
            return {
                "exists": True,
                "size_bytes": stat_info.st_size,
                "size_kb": round(stat_info.st_size / 1024, 2),
                "modified": datetime.fromtimestamp(stat_info.st_mtime).strftime("%Y-%m-%d %H:%M:%S"),
                "lines": len(open(filepath, 'r', encoding='utf-8', errors='ignore').readlines())
            }
        except Exception as e:
            return {"exists": False, "error": str(e)}
    
    def list_logs(self) -> list:
        """
        List all log files in the log directory.
        
        Returns:
            List of log file paths
        """
        try:
            if not os.path.exists(self.log_dir):
                return []
            
            log_files = [os.path.join(self.log_dir, f) for f in os.listdir(self.log_dir) 
                        if f.endswith('.log')]
            return sorted(log_files, reverse=True)
        except Exception:
            return []
    
    def clear_logs(self) -> bool:
        """
        Clear all log files.
        
        Returns:
            True if successful
        """
        try:
            for log_file in self.list_logs():
                os.remove(log_file)
            return True
        except Exception:
            return False
