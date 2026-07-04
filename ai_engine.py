"""
🧠 AI Engine (Ollama - Offline AI)
Features:
- Smart file categorization
- Smart renaming
- Batch processing
- Fallback to basic logic
"""

import ollama
import subprocess

def start_ollama():
    try:
        subprocess.Popen(["ollama", "run", "phi3"])
    except:
        print("⚠️ Ollama not started")


class AIEngine:

    def __init__(self, model: str = "phi3"):
        self.model = model
        start_ollama()

    # ==============================
    # 📂 BASIC CATEGORY (FAST - NO AI)
    # ==============================
    def basic_category(self, filename: str) -> str:
        ext = filename.lower().split('.')[-1]

        mapping = {
            "Images": ["jpg", "jpeg", "png", "gif", "webp"],
            "Videos": ["mp4", "mkv", "avi", "mov"],
            "Documents": ["pdf", "docx", "txt", "ppt", "xlsx"],
            "Code": ["py", "js", "java", "cpp", "html", "css"],
            "Audio": ["mp3", "wav", "aac"]
        }

        for category, extensions in mapping.items():
            if ext in extensions:
                return category

        return "Others"

    # ==============================
    # 🧠 AI CATEGORY
    # ==============================
    def get_category(self, filename: str) -> str:
        prompt = f"""
Categorize this file into ONE category only:

Images, Videos, Documents, Code, Audio, Others

File: {filename}

Return ONLY the category name.
"""

        try:
            res = ollama.chat(
                model=self.model,
                messages=[{"role": "user", "content": prompt}]
            )

            text = res["message"]["content"].strip()

            allowed = ["Images", "Videos", "Documents", "Code", "Audio", "Others"]

            for cat in allowed:
                if cat.lower() in text.lower():
                    return cat

            return "Others"

        except Exception as e:
            print("❌ AI category error:", e)
            return self.basic_category(filename)

    # ==============================
    # 🏷️ AI RENAME
    # ==============================
    def rename_file(self, filename: str) -> str:
        prompt = f"""
Create a short, clean filename.

Rules:
- Keep original extension
- Use underscores instead of spaces
- No special characters
- Return ONLY filename

File: {filename}
"""

        try:
            res = ollama.chat(
                model=self.model,
                messages=[{"role": "user", "content": prompt}]
            )

            name = res["message"]["content"].strip()

            # cleanup safety
            name = name.replace(" ", "_").replace("\n", "")

            return name if name else filename

        except Exception as e:
            print("❌ AI rename error:", e)
            return filename

    # ==============================
    # 🚀 BATCH CATEGORY
    # ==============================
    def get_categories_batch(self, filenames: list) -> dict:
        if not filenames:
            return {}

        prompt = "Categorize each file into one category:\nImages, Videos, Documents, Code, Audio, Others\n\n"

        for f in filenames:
            prompt += f"- {f}\n"

        prompt += "\nReturn format:\nfilename: category"

        try:
            res = ollama.chat(
                model=self.model,
                messages=[{"role": "user", "content": prompt}]
            )

            lines = res["message"]["content"].strip().split("\n")
            result = {}

            for line in lines:
                if ":" in line:
                    name, cat = line.split(":", 1)
                    result[name.strip()] = cat.strip()

            return result

        except Exception as e:
            print("❌ Batch category error:", e)
            return {}

    # ==============================
    # 🚀 BATCH RENAME
    # ==============================
    def rename_files_batch(self, filenames: list) -> dict:
        if not filenames:
            return {}

        prompt = "Rename files cleanly. Keep extension.\n\n"

        for f in filenames:
            prompt += f"- {f}\n"

        prompt += "\nReturn format:\nold_name: new_name"

        try:
            res = ollama.chat(
                model=self.model,
                messages=[{"role": "user", "content": prompt}]
            )

            lines = res["message"]["content"].strip().split("\n")
            result = {}

            for line in lines:
                if ":" in line:
                    old, new = line.split(":", 1)
                    result[old.strip()] = new.strip()

            return result

        except Exception as e:
            print("❌ Batch rename error:", e)
            return {}

    # ==============================
    # 🔄 SMART CATEGORY
    # ==============================
    def smart_category(self, filename: str) -> str:
        basic = self.basic_category(filename)

        if basic != "Others":
            return basic

        return self.get_category(filename)

    # ==============================
    # 🔄 SMART RENAME
    # ==============================
    def smart_rename(self, filename: str) -> str:
        name = self.rename_file(filename)
        return name if name and len(name) > 3 else filename