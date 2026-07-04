import tkinter as tk
from tkinter import filedialog, messagebox
from organizer import FileOrganizer


class App:

    def __init__(self, root):
        self.root = root
        self.root.title("🧠 AI File Organizer")
        self.root.geometry("500x300")

        self.folder_path = ""

        # 📂 Select Folder
        self.label = tk.Label(root, text="Select Folder", font=("Arial", 12))
        self.label.pack(pady=10)

        self.path_entry = tk.Entry(root, width=50)
        self.path_entry.pack(pady=5)

        self.browse_btn = tk.Button(root, text="Browse", command=self.browse_folder)
        self.browse_btn.pack(pady=5)

        # 🚀 Organize Button
        self.organize_btn = tk.Button(root, text="Organize Files", bg="green", fg="white",
                                      command=self.organize)
        self.organize_btn.pack(pady=15)

        # 🔁 Undo Button
        self.undo_btn = tk.Button(root, text="Undo Last Action", bg="orange",
                                 command=self.undo)
        self.undo_btn.pack(pady=5)

    def browse_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.folder_path = folder
            self.path_entry.delete(0, tk.END)
            self.path_entry.insert(0, folder)

    def organize(self):
        if not self.folder_path:
            messagebox.showerror("Error", "Please select a folder")
            return

        organizer = FileOrganizer(self.folder_path)

        moved, skipped, errors = organizer.organize()

        messagebox.showinfo(
            "Done",
            f"✅ Moved: {moved}\n⚠️ Skipped: {skipped}\n❌ Errors: {len(errors)}"
        )

    def undo(self):
        if not self.folder_path:
            messagebox.showerror("Error", "Select folder first")
            return

        organizer = FileOrganizer(self.folder_path)
        organizer.undo()
        messagebox.showinfo("Undo", "🔁 Undo completed")


if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()