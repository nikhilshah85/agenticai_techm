from pathlib import Path

folder = Path("lab_files")
folder.mkdir(exist_ok=True)
path = folder / "notes22.txt"

try:
    with path.open("r", encoding="utf-8") as file:
        print(file.read())
        print(path.exists())
except FileNotFoundError:
        print("Sorry the file you requested to read does not exist")
