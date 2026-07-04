"""
Utility functions for the File Organizer project.
Improved version with better structure, logging, and flexibility.
"""

import os
import logging
from pathlib import Path
from typing import Tuple, List, Dict

# Setup logging
logging.basicConfig(level=logging.INFO, format="%(message)s")

# Global category config (easier to modify later)
FILE_CATEGORIES = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp', '.ico', '.tiff', '.raw'],
    'Documents': ['.pdf', '.doc', '.docx', '.txt', '.xls', '.xlsx', '.ppt', '.pptx',
                  '.odt', '.ods', '.odp', '.rtf', '.csv', '.md'],
    'Videos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm', '.m4v', '.mpeg', '.mpg'],
    'Audio': ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma', '.m4a', '.opus'],
    'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2'],
    'Code': ['.py', '.js', '.html', '.css', '.java', '.cpp', '.c', '.json', '.xml', '.sql']
}


def get_file_category(file_extension: str) -> str:
    """Return category name based on file extension."""
    ext = file_extension.lower()

    for category, extensions in FILE_CATEGORIES.items():
        if ext in extensions:
            return category

    return 'Others'


def is_valid_directory(path: str) -> Tuple[bool, str]:
    """Validate directory path."""
    try:
        dir_path = Path(path)

        if not dir_path.exists():
            return False, "Path does not exist."

        if not dir_path.is_dir():
            return False, "Path is not a directory."

        if not os.access(path, os.R_OK):
            return False, "No read permission."

        if not os.access(path, os.W_OK):
            return False, "No write permission."

        return True, ""

    except Exception as e:
        return False, f"Invalid path: {str(e)}"


def get_files_in_directory(path: str, recursive: bool = False) -> List[Path]:
    """
    Get files from directory.

    Args:
        path: directory path
        recursive: scan subfolders if True
    """
    dir_path = Path(path)

    try:
        if recursive:
            return [f for f in dir_path.rglob("*") if f.is_file()]
        else:
            return [f for f in dir_path.iterdir() if f.is_file()]

    except Exception as e:
        logging.error(f"Error reading directory: {e}")
        return []


def create_folder_if_not_exists(parent_path: Path, folder_name: str) -> Path:
    """Create folder safely."""
    folder_path = parent_path / folder_name

    try:
        folder_path.mkdir(parents=True, exist_ok=True)
    except Exception as e:
        logging.error(f"Error creating folder {folder_name}: {e}")

    return folder_path


def count_files_by_category(files: List[Path]) -> Dict[str, int]:
    """Count files by category."""
    counts = {}

    for file in files:
        category = get_file_category(file.suffix)
        counts[category] = counts.get(category, 0) + 1

    return counts


def format_file_size(size_bytes: int) -> str:
    """Convert bytes into readable format."""
    for unit in ['B', 'KB', 'MB', 'GB', 'TB', 'PB']:
        if size_bytes < 1024:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024