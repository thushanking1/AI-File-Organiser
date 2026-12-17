# 📂 AI File Organiser

A Python-based automation tool that automatically
organises files in the Downloads folder according
to their file extensions.

## 🚀 Features

- Automatic Downloads folder scanning
- File categorisation based on extensions
- Automatic category folder creation
- Automatic file movement
- Duplicate filename protection
- Case-insensitive extension recognition
- Skips unrecognised file types

## 📁 Supported File Categories

| Category | Extensions |
|---|---|
| Documents | .pdf, .docx, .doc, .txt, .md |
| Images | .jpg, .jpeg, .png, .gif |
| Videos | .mp4, .mkv, .avi |
| Music | .mp3, .wav |
| Applications | .exe, .msi |
| Archives | .zip, .rar, .7z |
| Networking | .pkt, .pka, .pksz |
| Programming | .py, .html, .css, .js |
| Data | .json, .csv, .xml |
| Emails | .eml |

## 🛠️ Technologies Used

- Python
- Pathlib
- Shutil

## ⚙️ How It Works

1. Locate the user's Downloads folder.
2. Scan the files inside the folder.
3. Identify each file's extension.
4. Match the extension to a predefined category.
5. Create the destination folder if necessary.
6. Check whether the destination file already exists.
7. Move the file into the correct category.

## 💻 Installation and Usage

Make sure Python is installed on your computer.

Clone or download this repository.

Run the application:

```bash
python main.py
```

No external Python libraries are required.

## 📊 Example Output

```text
Moved: cat.jpg ---> Images
Moved: report.pdf ---> Documents
Moved: setup.exe ---> Applications
Moved: files.zip ---> Archives
Moved: network.pkt ---> Networking
```

## 🔒 Safety Features

- Skips existing destination filenames
- Ignores unsupported file extensions
- Does not intentionally delete files
- Skips symbolic-link source files

Test the application using sample files before
running it on your actual Downloads folder.

## 📚 Learning Outcomes

- Python file handling
- Working with dictionaries
- Nested loops and conditional statements
- Directory management
- File system automation
- Path manipulation

## 🧠 Project Status

Version 1.0 — Completed

This version uses rule-based automation rather
than machine learning. Files are organised when
the script is executed.

## 👨‍💻 Author

Thushan Rasanjna

Cybersecurity Student | Python Developer

## ⭐ Support

If you find this project useful, consider giving
the repository a star.
