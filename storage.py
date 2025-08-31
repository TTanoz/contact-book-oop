import json
import json
from pathlib import Path
from typing import List, Any, Dict


def load_data(path: Path) -> Dict[str, Any]:
    """
    Load data from JSON file.
    If file does not exist, is empty, or invalid, return default structure.
    """
    if not path.exists():
        return {"contacts": [], "next_id": 1}

    text = path.read_text(encoding="utf-8").strip()
    if not text:
        return {"contacts": [], "next_id": 1}

    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return {"contacts": [], "next_id": 1}

    if not isinstance(data, dict):
        return {"contacts": [], "next_id": 1}

    if "contacts" not in data or "next_id" not in data:
        return {"contacts": [], "next_id": 1}

    # Ensure shapes
    contacts = data.get("contacts")
    next_id = data.get("next_id")
    if not isinstance(contacts, list) or not isinstance(next_id, int):
        return {"contacts": [], "next_id": 1}

    return {"contacts": contacts, "next_id": next_id}


def save_data(path: Path, contacts: List[object], next_id: int) -> None:
    """
    Save contacts and next_id into JSON file with pretty formatting.
    Creates parent directories if missing.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    data = {
        "contacts": [getattr(contact, "__dict__", contact) for contact in contacts],
        "next_id": int(next_id),
    }
    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
