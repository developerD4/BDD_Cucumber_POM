import os
import json
from datetime import datetime


def get_timestamp() -> str:
    """Return a filesystem-safe timestamp string."""
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def ensure_dir(path: str):
    """Create directory if it doesn't exist."""
    os.makedirs(path, exist_ok=True)


def save_json(data: dict, path: str):
    """Save a dict as a formatted JSON file."""
    ensure_dir(os.path.dirname(path))
    with open(path, "w") as f:
        json.dump(data, f, indent=2)
    print(f"JSON saved → {path}")


def safe_filename(name: str, max_len: int = 60) -> str:
    """Convert a string to a safe filename."""
    return "".join(
        c if c.isalnum() or c in "-_" else "_" for c in name
    ).strip("_")[:max_len]
