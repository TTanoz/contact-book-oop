from pathlib import Path

from models import Contact
from storage import load_data, save_data


def test_load_data_with_no_file(tmp_path: Path):
    path = tmp_path / "nope.json"
    data = load_data(path)
    assert data == {"contacts": [], "next_id": 1}


def test_save_and_load_data_roundtrip(tmp_path: Path):
    path = tmp_path / "contacts.json"
    contacts = [Contact(1, "Ali", "123", "a@x", ["friend"])]
    save_data(path, contacts, next_id=2)

    assert path.exists()
    data = load_data(path)
    assert data["next_id"] == 2
    assert isinstance(data["contacts"], list)
    assert data["contacts"][0]["name"] == "Ali"
    assert data["contacts"][0]["phone"] == "123"
    assert data["contacts"][0]["email"] == "a@x"
    assert data["contacts"][0]["tags"] == ["friend"]


def test_load_data_with_invalid_json(tmp_path: Path):
    path = tmp_path / "broken.json"
    path.write_text("{not-valid-json", encoding="utf-8")
    data = load_data(path)
    assert data == {"contacts": [], "next_id": 1}
