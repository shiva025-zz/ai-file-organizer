<<<<<<< HEAD
# File Organizer

A simple, beginner-friendly Python CLI tool that automatically organizes files in a directory by their type.

## Description

File Organizer helps you clean up messy folders by sorting files into categorized subfolders. Simply provide a directory path, and the tool will:

- Scan all files in the directory
- Categorize them by file extension
- Create organized folders (Images, Documents, Videos, etc.)
- Move files into their respective folders

Perfect for organizing Downloads, Desktop, or any cluttered directory!

## Features

- **Smart Categorization**: Automatically detects 6 file categories plus "Others"
  - Images (jpg, png, gif, svg, etc.)
  - Documents (pdf, doc, docx, txt, etc.)
  - Videos (mp4, avi, mkv, etc.)
  - Audio (mp3, wav, flac, etc.)
  - Archives (zip, rar, 7z, etc.)
  - Code (py, js, html, css, etc.)

- **Safe Operations**:
  - Handles duplicate filenames by adding numbered suffixes
  - Skips hidden and system files
  - Validates directory access before processing

- **User-Friendly CLI**:
  - Interactive prompts with clear instructions
  - Preview of files before organizing
  - Summary report after completion

- **Error Handling**:
  - Graceful handling of permission issues
  - Invalid path detection
  - Clear error messages

## Tech Stack

- **Language**: Python 3.6+
- **Standard Libraries**: `os`, `shutil`, `pathlib`
- **No external dependencies required**

## Project Structure

```
file_organizer/
├── main.py          # Entry point and CLI interface
├── organizer.py     # Core organization logic
├── utils.py         # Helper functions
└── README.md        # Project documentation
```

## How to Run

### Prerequisites

- Python 3.6 or higher installed on your system

### Running the Tool

1. Clone or download this repository:
   ```bash
   git clone https://github.com/yourusername/file-organizer.git
   cd file-organizer
   ```

2. Navigate to the project directory:
   ```bash
   cd file_organizer
   ```

3. Run the program:
   ```bash
   python main.py
   ```

4. Follow the on-screen prompts:
   - Enter the directory path you want to organize
   - Review the file summary
   - Confirm to proceed with organization

### Example Usage

```
$ python main.py

==================================================
       FILE ORGANIZER
==================================================

This tool organizes files into folders by type:
  - Images    (jpg, png, gif, etc.)
  - Documents (pdf, doc, txt, etc.)
  - Videos    (mp4, avi, mkv, etc.)
  ...

Enter the directory path to organize.

Directory path: /Users/username/Downloads

Directory: /Users/username/Downloads
--------------------------------------------------

File summary:
  Documents: 15 file(s)
  Images: 8 file(s)
  Videos: 3 file(s)
  Total: 26 file(s)

Proceed? (yes/no): yes

Organizing files...

  Created folder: Documents
  Moved: resume.pdf -> Documents/
  Moved: notes.txt -> Documents/
  ...

==================================================
       ORGANIZATION COMPLETE
==================================================

Files moved:    26
Files skipped:  2

Your files have been organized!
```

## Notes

- The tool only processes files in the root of the specified directory (non-recursive)
- Files already in category folders are skipped
- Hidden files (starting with `.`) and system files are preserved in place
- Original directory structure is not modified (files are only moved, not deleted)

## License

MIT License - Feel free to use and modify for your own projects.

## Contributing

Contributions are welcome! Feel free to submit issues or pull requests.

---

*Built with Python for simple, effective file management.*
=======
# ai-file-organizer
🧠 AI-powered file organizer using local LLM (Ollama) with smart categorization &amp; renaming
>>>>>>> 551b5491073419d81a7c48fb17e41af82c07f1d7
