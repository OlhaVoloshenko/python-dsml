from pathlib import Path

directory = Path("./Med")

for path in directory.iterdir():
    print(path)