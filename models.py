import json
from pathlib import Path
from typing import List, Optional

from storage import load_data, save_data


class Contact:
    def __init__(self, id: int, name: str, phone: str = "", email: str = "", tags: Optional[List[str]] = None):
        # normalize
        self.id = id
        self.name = (name or "").strip()
        self.phone = (phone or "").strip()
        self.email = (email or "").strip()
        self.tags = [str(t).strip() for t in (tags or []) if str(t).strip()]

    def matches(self, query: str) -> bool:
        """Case-insensitive match against name/phone/email or any tag."""
        q = (query or "").lower().strip()
        if not q:
            return False
        name = self.name.lower()
        phone = self.phone.lower()
        email = self.email.lower()
        tag_list = [t.lower() for t in self.tags]
        return q in name or q in phone or q in email or q in tag_list

    def summary(self) -> str:
        return f"{self.id} | {self.name} | {self.phone} | {self.email} | {', '.join(self.tags)}"


class ContactBook:
    def __init__(self, data_path: str | Path = "data/contacts.json"):
        self.data_path = Path(data_path)
        self.contacts: List[Contact] = []
        self.next_id: int = 1

    # ---- Persistence ----
    def load(self) -> None:
        data = load_data(self.data_path)
        self.next_id = int(data.get("next_id", 1))
        raw_list = data.get("contacts", [])
        self.contacts = [
            Contact(
                id=int(c.get("id", 0)),
                name=c.get("name", ""),
                phone=c.get("phone", ""),
                email=c.get("email", ""),
                tags=c.get("tags", []),
            )
            for c in raw_list
        ]

    def save(self) -> None:
        save_data(self.data_path, self.contacts, self.next_id)

    # ---- CRUD ----
    def add_contact(self, name: str, phone: str = "", email: str = "", tags: Optional[List[str]] = None) -> Optional[Contact]:
        if not (name or "").strip():
            print("Name cannot be empty")
            return None
        new = Contact(self.next_id, name, phone, email, tags or [])
        self.contacts.append(new)
        self.next_id += 1
        self.save()
        return new

    def list_contacts(self) -> List[Contact]:
        return self.contacts

    def find(self, query: str) -> List[Contact]:
        return [c for c in self.contacts if c.matches(query)]

    def update_contact(self, contact_id: int, **fields) -> bool:
        for c in self.contacts:
            if c.id == contact_id:
                if "name" in fields and (fields["name"] or "").strip():
                    c.name = fields["name"].strip()
                if "phone" in fields and fields["phone"] is not None:
                    c.phone = str(fields["phone"]).strip()
                if "email" in fields and fields["email"] is not None:
                    c.email = str(fields["email"]).strip()
                if "tags" in fields:
                    c.tags = [str(t).strip() for t in (fields["tags"] or []) if str(t).strip()]
                self.save()
                return True
        return False

    def delete_contact(self, contact_id: int) -> bool:
        for i, c in enumerate(self.contacts):
            if c.id == contact_id:
                del self.contacts[i]
                self.save()
                return True
        return False
