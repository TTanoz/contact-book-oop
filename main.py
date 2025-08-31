from models import ContactBook
from utils import safe_int_input, parse_tags, confirm_action

def show_menu():
    print("\n=== CONTACT BOOK MENU ===")
    print("1. Add Contact")
    print("2. List Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Save Contacts")
    print("7. Exit")

def main():
    book = ContactBook("data/contacts.json")
    book.load()
    print("📒 Contact Book loaded.")

    while True:
        show_menu()
        choice = safe_int_input("\nEnter your choice (1-7): ")

        # 1) Add Contact
        if choice == 1:
            name = input("Enter name: ").strip()
            phone = input("Enter phone (optional): ").strip()
            email = input("Enter email (optional): ").strip()
            tags_input = input("Enter tags (comma-separated, optional): ").strip()
            tags = parse_tags(tags_input)
            added = book.add_contact(name, phone, email, tags)
            if added:
                print(f"✅ Added: {added.summary()}")

        # 2) List Contacts
        elif choice == 2:
            if not book.contacts:
                print("⚠️ No contacts found.")
            else:
                print("\n--- All Contacts ---")
                for c in book.list_contacts():
                    print(c.summary())

        # 3) Search
        elif choice == 3:
            query = input("Enter search query: ").strip()
            results = book.find(query)
            if not results:
                print("⚠️ No match found.")
            else:
                print("\n--- Search Results ---")
                for c in results:
                    print(c.summary())

        # 4) Update Contact
        elif choice == 4:
            cid = safe_int_input("Enter contact ID to update: ")
            contact = next((c for c in book.contacts if c.id == cid), None)
            if not contact:
                print("❌ Contact not found.")
                continue
            print(f"Updating contact: {contact.summary()}")
            name = input("New name (leave blank to skip): ").strip()
            phone = input("New phone (leave blank to skip): ").strip()
            email = input("New email (leave blank to skip): ").strip()
            tags_raw = input("New tags (comma-separated, leave blank to skip): ").strip()
            tags = parse_tags(tags_raw) if tags_raw else None

            updated = book.update_contact(cid, name=name or None, phone=phone or None, email=email or None, tags=tags)
            if updated:
                print("✅ Contact updated.")
            else:
                print("❌ Update failed.")

        # 5) Delete Contact
        elif choice == 5:
            cid = safe_int_input("Enter contact ID to delete: ")
            if confirm_action("Are you sure you want to delete this contact?"):
                deleted = book.delete_contact(cid)
                print("✅ Contact deleted." if deleted else "❌ Contact not found.")
            else:
                print("Deletion canceled.")

        # 6) Save
        elif choice == 6:
            book.save()
            print("💾 Contacts saved manually.")

        # 7) Exit
        elif choice == 7:
            if confirm_action("Save before exiting?"):
                book.save()
                print("💾 Saved before exit.")
            print("👋 Goodbye!")
            break

        else:
            print("❌ Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
