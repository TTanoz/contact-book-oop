from models import Contact, ContactBook


def test_contact_creation():
    c = Contact(1, "Ali", "123", "ali@mail.com", ["friend"])
    assert c.id == 1
    assert c.name == "Ali"
    assert c.phone == "123"
    assert c.email == "ali@mail.com"
    assert "friend" in c.tags


def test_contact_matches_variants():
    c = Contact(1, "Ali Veli", "555-1234", "ali@example.com", ["Work"])
    assert c.matches("ali")
    assert c.matches("veli")
    assert c.matches("555")
    assert c.matches("work")
    assert not c.matches("zzz")


def test_contact_summary_contains_fields():
    c = Contact(1, "Ali", "123", "ali@mail.com", ["work", "gym"])
    s = c.summary()
    assert "Ali" in s and "123" in s and "ali@mail.com" in s and "work" in s


def test_add_contact_increments_id(no_io_book: ContactBook):
    c1 = no_io_book.add_contact("Ali", "123")
    c2 = no_io_book.add_contact("Veli", "456")
    assert c1.id == 1
    assert c2.id == 2
    assert len(no_io_book.contacts) == 2


def test_find_contact(no_io_book: ContactBook):
    no_io_book.add_contact("Ali", "123")
    no_io_book.add_contact("Veli", "456")
    res = no_io_book.find("veli")
    assert len(res) == 1
    assert res[0].name == "Veli"


def test_update_contact_fields(no_io_book: ContactBook):
    c = no_io_book.add_contact("Ali", "123", "a@x", ["work"])
    ok = no_io_book.update_contact(c.id, phone="999", email="ali@new.com", tags=["friend"])
    assert ok is True
    assert c.phone == "999"
    assert c.email == "ali@new.com"
    assert c.tags == ["friend"]


def test_update_contact_not_found(no_io_book: ContactBook):
    no_io_book.add_contact("Ali")
    ok = no_io_book.update_contact(99, phone="000")
    assert ok is False


def test_delete_contact(no_io_book: ContactBook):
    c = no_io_book.add_contact("Ali")
    ok = no_io_book.delete_contact(c.id)
    assert ok is True
    assert len(no_io_book.contacts) == 0
