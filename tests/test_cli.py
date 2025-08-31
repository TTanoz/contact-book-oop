from models import ContactBook
import main


def test_show_menu_prints_header(capsys):
    main.show_menu()
    out = capsys.readouterr().out
    assert "CONTACT BOOK MENU" in out


def test_cli_like_add_and_list(no_io_book: ContactBook, capsys):
    # simulate "Add" then "List" behavior by calling book directly
    added = no_io_book.add_contact("Ali", "555-1111", "ali@example.com", ["friend", "work"])
    assert added is not None

    # "List" output simulation
    for c in no_io_book.list_contacts():
        print(c.summary())

    out = capsys.readouterr().out
    assert "Ali" in out
    assert "555-1111" in out
    assert "ali@example.com" in out
