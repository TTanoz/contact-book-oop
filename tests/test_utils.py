from utils import safe_int_input, parse_tags, yes_no_input, confirm_action


def test_parse_tags_basic():
    assert parse_tags("friend,work") == ["friend", "work"]


def test_parse_tags_trims_and_ignores_empty():
    assert parse_tags("  friend ,  work , , ") == ["friend", "work"]
    assert parse_tags("") == []


def test_safe_int_input(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "42")
    val = safe_int_input("Enter: ")
    assert val == 42


def test_yes_no_input_yes(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "y")
    assert yes_no_input("Continue?") is True


def test_yes_no_input_no(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "n")
    assert yes_no_input("Continue?") is False


def test_confirm_action(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "y")
    assert confirm_action("Are you sure?") is True
