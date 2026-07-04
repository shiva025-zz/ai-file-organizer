import customtkinter as ctk
from tkinter import filedialog
from organizer import FileOrganizer
import threading

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("🧠 AI File Organizer Pro")
        self.geometry("600x400")

        self.folder_path = ""

        # Title
        self.label = ctk.CTkLabel(self, text="AI File Organizer", font=("Arial", 20))
        self.label.pack(pady=15)

        # Path entry
        self.entry = ctk.CTkEntry(self, width=400)
        self.entry.pack(pady=10)

        # Browse
        self.browse_btn = ctk.CTkButton(self, text="Browse", command=self.browse)
        self.browse_btn.pack(pady=5)

        # Progress bar
        self.progress = ctk.CTkProgressBar(self, width=400)
        self.progress.pack(pady=10)
        self.progress.set(0)

        # Organize
        self.run_btn = ctk.CTkButton(self, text="🚀 Organize", command=self.run_thread)
        self.run_btn.pack(pady=10)

        # Log box
        self.log = ctk.CTkTextbox(self, width=500, height=120)
        self.log.pack(pady=10)

    def browse(self):
        folder = filedialog.askdirectory()
        if folder:
            self.folder_path = folder
            self.entry.delete(0, "end")
            self.entry.insert(0, folder)

    def log_msg(self, msg):
        self.log.insert("end", msg + "\n")
        self.log.see("end")

    def run_thread(self):
        thread = threading.Thread(target=self.organize)
        thread.start()

    def organize(self):
        if not self.folder_path:
            self.log_msg("❌ Select folder first")
            return

        self.progress.set(0.2)
        self.log_msg("🔍 Scanning files...")

        organizer = FileOrganizer(self.folder_path)

        moved, skipped, errors = organizer.organize()

        self.progress.set(1)

        self.log_msg(f"✅ Moved: {moved}")
        self.log_msg(f"⚠️ Skipped: {skipped}")
        self.log_msg(f"❌ Errors: {len(errors)}")


if __name__ == "__main__":
    app = App()
    app.mainloop()