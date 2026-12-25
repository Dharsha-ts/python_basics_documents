"""Contact directory using dictionaries and JSON."""

import json


def normalize_name(name):
    return name.strip().lower()


def find_contact(contacts, name):
    key = normalize_name(name)
    contact = contacts.get(key)

    if contact is None:
        return None

    return contact


def update_phone(contacts, name, phone):
    key = normalize_name(name)
    contact = contacts.get(key)

    if contact is None:
        return False

    if not phone.strip().isdigit():
        return False

    contact["phone"] = phone.strip()
    return True


def format_contacts(contacts):
    return {
        key: contact["phone"]
        for key, contact in sorted(contacts.items())
    }


def main():
    contacts = {
        "asha": {"name": "Asha", "phone": "9876543210", "email": "asha@example.com"},
        "bob": {"name": "Bob", "phone": "9123456780", "email": "bob@example.com"},
        "chen": {"name": "Chen", "phone": "9988776655", "email": "chen@example.com"},
    }

    print("Contacts:")
    for key, phone in format_contacts(contacts).items():
        print(f"{key} -> {phone}")

    found = find_contact(contacts, "  Asha ")
    print()
    if found:
        print(f"Found: {found['name']} - {found['phone']}")
    else:
        print("Contact not found")

    updated = update_phone(contacts, "Bob", "9000000000")
    print("\nUpdated contacts:")
    if not updated:
        print("Update failed")
    for key, phone in format_contacts(contacts).items():
        print(f"{key} -> {phone}")

    print("\nJSON:")
    print(json.dumps(contacts, indent=2))


if __name__ == "__main__":
    main()
