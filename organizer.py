import os
import shutil
from pathlib import Path

# تصنيفات الملفات حسب اللاحقة
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".webp", ".gif"],
    "Design": [".psd", ".ai", ".eps", ".svg", ".aep", ".prproj"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".csv"],
    "Archives": [".zip", ".rar", ".7z"],
}


def organize_folder(target_dir: str) -> None:
  path = Path(target_dir)
  if not path.exists():
    print(f"Folder not found: {target_dir}")
    return

  moved_count = 0
  for item in path.iterdir():
    if item.is_file():
      ext = item.suffix.lower()
      for folder_name, extensions in FILE_TYPES.items():
        if ext in extensions:
          dest_folder = path / folder_name
          dest_folder.mkdir(exist_ok=True)
          shutil.move(str(item), str(dest_folder / item.name))
          moved_count += 1
          break

  print(f"Done! Moved {moved_count} files.")


if __name__ == "__main__":
  folder = input("Enter folder path to organize: ").strip()
  organize_folder(folder)
