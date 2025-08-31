import json
import pytest
from pathlib import Path

from models import ContactBook
import storage


@pytest.fixture
def tmp_data_path(tmp_path: Path) -> Path:
    """
    Returns a temporary data/contacts.json path for each test.
    """
    data_dir = tmp_path / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    path = data_dir / "contacts.json"
    # Optional: create an empty initial file
    path.write_text(json.dumps({"contacts": [], "next_id": 1}, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


@pytest.fixture
def fresh_book(tmp_data_path: Path) -> ContactBook:
    """
    Returns a fresh ContactBook instance using a real I/O file
    in the temporary directory. Good for integration-like tests.
    """
    book = ContactBook(tmp_data_path)
    book.load()
    return book


@pytest.fixture
def no_io_book(monkeypatch, tmp_data_path: Path) -> ContactBook:
    """
    Returns a ContactBook instance with file I/O mocked out.
    Useful for fast, isolated unit tests.
    """
    # Dummy save_data with the correct signature
    def dummy_save_data(path, contacts, next_id):
        # No-op, or optionally write to a temp file
        print("Mock save_data called.")

    # Dummy load_data always returns a clean structure
    def dummy_load_data(path):
        return {"contacts": [], "next_id": 1}

    monkeypatch.setattr(storage, "save_data", dummy_save_data)
    monkeypatch.setattr(storage, "load_data", dummy_load_data)

    book = ContactBook(tmp_data_path)
    book.load()
    return book


@pytest.fixture
def capture_output(capsys):
    """
    Helper to capture stdout/stderr from functions that only print.
    """
    def _run(func, *args, **kwargs):
        func(*args, **kwargs)
        return capsys.readouterr()
    return _run


@pytest.fixture
def make_input(monkeypatch):
    """
    Provides a way to simulate sequential input() calls.
    Example:
        make_input(["Ali", "555", "mail@example.com", "friend,work"])
    """
    def _factory(answers):
        it = iter(answers)
        monkeypatch.setattr("builtins.input", lambda prompt="": next(it))
    return _factory
