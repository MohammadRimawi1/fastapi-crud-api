from pathlib import Path # for working with file paths in a clean way
import json

DATA_DIR = Path("data")
DATA_FILE = DATA_DIR / "issues.json"

def load_data():
    if DATA_FILE.exists():
        with open(DATA_FILE, "r") as f:
            content = f.read()
            if content.strip():
                return json.loads(content)
    return []

def save_data(data):
    DATA_DIR.mkdir(parents=True, exist_ok=True) # This creates a folder if it doesn't exist
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

# === with open() === : this is called "Context Manager", it opens file, assigns it to variable f, automatically closes file when done
# with -> safely opem/close files

# .mkdir() -> creates a directory

# json.loads --> JSON to python dict
# json.dumps --> Saves python list into file as formatted JSON (python to JSON string)
