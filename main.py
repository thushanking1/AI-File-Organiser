from pathlib import Path
import shutil

folder = Path.home() / "DOWNLOADS"

categories = {
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".md"],
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Music": [".mp3", ".wav"],
    "Applications": [".exe", ".msi"],
    "Archives": [".zip", ".rar", ".7z"],
    "Networking": [".pkt", ".pka", ".pksz"],
    "Programming": [".py", ".html", ".css", ".js"],
    "Data": [".json", ".csv", ".xml"],
    "Emails": [".eml"]
}

for file in folder.iterdir():
    if file.is_file():
        extension = file.suffix.lower()

        for category, extensions in categories.items():
            if extension in extensions:

                destination = folder / category
                destination.mkdir(exist_ok=True)

                new_path = destination / file.name

                if new_path.exists():
                    print("Skipped:", file.name)
                else:
                    shutil.move(str(file), str(new_path))
                    print("Moved:", file.name, "--->", category)

                break
