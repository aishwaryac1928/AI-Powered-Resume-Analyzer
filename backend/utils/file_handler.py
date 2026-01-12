"""
File Handler - Utility for file operations
"""

import os
import shutil
from typing import List, Optional
from datetime import datetime


class FileHandler:
    """Handle file operations for the resume analyzer"""
    
    def __init__(self):
        """Initialize file handler"""
        pass
    
    def save_file(self, file_data, filename: str, directory: str) -> str:
        """
        Save uploaded file to directory
        
        Args:
            file_data: File data
            filename: Name of the file
            directory: Directory to save to
            
        Returns:
            Path to saved file
        """
        os.makedirs(directory, exist_ok=True)
        
        filepath = os.path.join(directory, filename)
        
        with open(filepath, 'wb') as f:
            f.write(file_data)
        
        return filepath
    
    def delete_file(self, filepath: str) -> bool:
        """
        Delete a file
        
        Args:
            filepath: Path to file
            
        Returns:
            True if deleted successfully
        """
        try:
            if os.path.exists(filepath):
                os.remove(filepath)
                return True
            return False
        except Exception as e:
            print(f"Error deleting file: {e}")
            return False
    
    def list_files(self, directory: str, extension: Optional[str] = None) -> List[str]:
        """
        List files in directory
        
        Args:
            directory: Directory to list
            extension: Filter by extension (optional)
            
        Returns:
            List of filenames
        """
        if not os.path.exists(directory):
            return []
        
        files = os.listdir(directory)
        
        if extension:
            files = [f for f in files if f.endswith(extension)]
        
        return sorted(files, key=lambda x: os.path.getmtime(os.path.join(directory, x)), reverse=True)
    
    def get_file_info(self, filepath: str) -> dict:
        """
        Get file information
        
        Args:
            filepath: Path to file
            
        Returns:
            Dictionary with file info
        """
        if not os.path.exists(filepath):
            return {}
        
        stat = os.stat(filepath)
        
        return {
            'filename': os.path.basename(filepath),
            'size': stat.st_size,
            'size_mb': round(stat.st_size / (1024 * 1024), 2),
            'created': datetime.fromtimestamp(stat.st_ctime).isoformat(),
            'modified': datetime.fromtimestamp(stat.st_mtime).isoformat()
        }
    
    def clean_old_files(self, directory: str, days: int = 7) -> int:
        """
        Clean files older than specified days
        
        Args:
            directory: Directory to clean
            days: Delete files older than this many days
            
        Returns:
            Number of files deleted
        """
        if not os.path.exists(directory):
            return 0
        
        deleted_count = 0
        current_time = datetime.now().timestamp()
        cutoff_time = current_time - (days * 24 * 60 * 60)
        
        for filename in os.listdir(directory):
            filepath = os.path.join(directory, filename)
            
            if os.path.isfile(filepath):
                file_time = os.path.getmtime(filepath)
                
                if file_time < cutoff_time:
                    try:
                        os.remove(filepath)
                        deleted_count += 1
                    except Exception as e:
                        print(f"Error deleting {filepath}: {e}")
        
        return deleted_count
    
    def ensure_directory(self, directory: str):
        """Ensure directory exists"""
        os.makedirs(directory, exist_ok=True)
