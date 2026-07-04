"""
🧠 AI-Powered File Organizer (Ollama Version)
Features:
- AI categorization (offline)
- Smart renaming
- Batch processing (fast)
- Undo support
- Recursive scan
"""

import shutil
import json
from pathlib import Path
from typing import Tuple, List, Dict

from ai_engine import AIEngine
from utils import create_folder_if_not_exists, get_files_in_directory

UNDO_FILE = "undo_log.json"


class FileOrganizer:

    EXCLUDED_FILES = {'.DS_Store', 'Thumbs.db', '.gitignore'}

    def __init__(self, directory_path: str):
        self.source_path = Path(directory_path)
        self.files_moved = 0
        self.files_skipped = 0
        self.errors: List[str] = []
        self.history: Dict[str, str] = {}

        # 🧠 Local AI Engine (Ollama)
        self.ai = AIEngine()

    # ==============================
    # 🚀 MAIN ORGANIZER
    # ==============================
    def organize(self, dry_run: bool = False, recursive: bool = False) -> Tuple[int, int, List[str]]:
        files = get_files_in_directory(self.source_path, recursive)

        if not files:
            print("❌ No files found.")
            return 0, 0, []

        print(f"\n📁 Found {len(files)} file(s)\n")

        if dry_run:
            print("⚠️ DRY RUN MODE ENABLED\n")

        filenames = [f.name for f in files]

        # 🚀 Try batch AI (fast)
        ai_categories = self.ai.get_categories_batch(filenames)
        ai_renames = self.ai.rename_files_batch(filenames)

        for file in files:
            self._process_file(file, dry_run, ai_categories, ai_renames)

        if not dry_run:
            self._save_history()

        return self.files_moved, self.files_skipped, self.errors

    # ==============================
    # 📂 PROCESS FILE
    # ==============================
    def _process_file(self, file: Path, dry_run: bool,
                      ai_categories: dict, ai_renames: dict) -> None:

        # 🚫 Skip unwanted files
        if file.name in self.EXCLUDED_FILES or file.name.startswith('.'):
            self.files_skipped += 1
            return

        # 🚫 Skip already sorted folders
        if file.parent.name in self._get_all_categories():
            self.files_skipped += 1
            return

        # 🧠 Category (batch → fallback → basic)
        category = (
            ai_categories.get(file.name)
            or self.ai.smart_category(file.name)
        )

        # 🏷️ Rename (batch → fallback)
        new_name = (
            ai_renames.get(file.name)
            or self.ai.smart_rename(file.name)
        )

        if dry_run:
            print(f"[DRY RUN] {file.name} → {category}/{new_name}")
            self.files_moved += 1
            return

        success = self._move_file(file, category, new_name)

        if success:
            self.files_moved += 1
        else:
            self.files_skipped += 1

    # ==============================
    # 📦 MOVE FILE
    # ==============================
    def _move_file(self, file: Path, category: str, new_name: str) -> bool:
        try:
            destination_folder = create_folder_if_not_exists(self.source_path, category)

            destination = destination_folder / new_name

            # 🔁 Handle duplicates
            if destination.exists():
                destination = self._get_unique_filename(destination)

            shutil.move(str(file), str(destination))

            print(f"✅ {file.name} → {category}/{destination.name}")

            # 💾 Save undo history
            self.history[str(destination)] = str(file)

            return True

        except PermissionError:
            msg = f"❌ Permission denied: {file.name}"
            self.errors.append(msg)
            print(msg)
            return False

        except Exception as e:
            msg = f"❌ Error moving {file.name}: {e}"
            self.errors.append(msg)
            print(msg)
            return False

    # ==============================
    # 🧠 UNIQUE NAME HANDLER
    # ==============================
    def _get_unique_filename(self, file_path: Path) -> Path:
        counter = 1
        parent = file_path.parent
        stem = file_path.stem
        suffix = file_path.suffix

        while file_path.exists():
            file_path = parent / f"{stem}_{counter}{suffix}"
            counter += 1

        return file_path

    # ==============================
    # 📂 CATEGORY LIST
    # ==============================
    def _get_all_categories(self) -> set:
        config_file = Path("config.json")

        if config_file.exists():
            try:
                with open(config_file, "r") as f:
                    data = json.load(f)
                    return set(data.keys())
            except:
                pass

        # 🔁 Default categories
        return {
            "Images", "Documents", "Videos", "Audio",
            "Code", "Archives", "Finance",
            "Work", "Personal", "Others"
        } # ==============================
    # 💾 SAVE HISTORY
    # ==============================
    def _save_history(self):
        try:
            with open(UNDO_FILE, "w") as f:
                json.dump(self.history, f, indent=4)
        except Exception as e:
            print("❌ Could not save undo history:", e)

    # ==============================
    # 🔁 UNDO
    # ==============================
    def undo(self):
        undo_path = Path(UNDO_FILE)

        if not undo_path.exists():
            print("❌ No undo history found.")
            return

        try:
            with open(undo_path, "r") as f:
                history = json.load(f)

            for new_path, old_path in history.items():
                new = Path(new_path)
                old = Path(old_path)

                if new.exists():
                    old.parent.mkdir(parents=True, exist_ok=True)
                    shutil.move(str(new), str(old))
                    print(f"🔁 Restored: {new.name}")

            print("\n✅ Undo completed.")

        except Exception as e:
            print("❌ Undo failed:", e)

    # ==============================
    # 📊 SUMMARY
    # ==============================
    def get_summary(self) -> dict:
        return {
            "files_moved": self.files_moved,
            "files_skipped": self.files_skipped,
            "errors": len(self.errors),
            "error_details": self.errors
        }