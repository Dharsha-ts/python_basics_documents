# Day 06: Dictionaries & JSON

This lesson teaches Python dictionaries, nested data, dictionary comprehensions, and basic JSON conversion. You will build a contact directory.

## 1. Creating a Dictionary

A dictionary stores values by unique keys.

```python
contact = {
    "name": "Asha",
    "phone": "9876543210",
}
print(contact["name"])
```

Expected output:

```text
Asha
```

Use dictionary keys for fast lookups by a meaningful identifier.

## 2. Accessing Values Safely

Direct access raises `KeyError` if a key does not exist.

```python
contact = {"name": "Asha"}

print(contact.get("phone"))
print(contact.get("phone", "Not provided"))
```

Expected output:

```text
None
Not provided
```

Prefer `get()` when a key may be missing.

## 3. Adding and Updating Entries

```python
contact = {"name": "Asha"}
contact["phone"] = "9876543210"
contact["name"] = "Asha Kumar"

print(contact)
```

Expected output:

```text
{'name': 'Asha Kumar', 'phone': '9876543210'}
```

Assigning an existing key updates its value. Assigning a new key adds it.

## 4. Iterating Over Dictionaries

```python
contact = {"name": "Asha", "phone": "9876543210"}

for key, value in contact.items():
    print(f"{key}: {value}")
```

Use `keys()`, `values()`, or `items()` for loops that need specific parts of a dictionary.

## 5. Nested Dictionaries

```python
contacts = {
    "asha": {"phone": "9876543210", "email": "asha@example.com"},
    "bob": {"phone": "9123456780", "email": "bob@example.com"},
}

print(contacts["asha"]["email"])
```

Expected output:

```text
asha@example.com
```

Nested dictionaries represent structured records.

## 6. Dictionary Comprehensions

A dictionary comprehension builds a dictionary from an iterable.

```python
scores = {"Asha": 85, "Bob": 92, "Chen": 78}
passed = {name: score for name, score in scores.items() if score >= 80}

print(passed)
```

Expected output:

```text
{'Asha': 85, 'Bob': 92}
```

The syntax is `{key_expression: value_expression for item in iterable if condition}`.

## 7. JSON Basics

`json.dumps()` converts a Python dictionary to JSON text. `json.loads()` converts JSON text back into Python data.

```python
import json

contacts = {"asha": {"phone": "9876543210"}}
text = json.dumps(contacts, indent=2)
loaded = json.loads(text)

print(text)
print(loaded["asha"]["phone"])
```

## POC: Contact Directory

The POC stores contacts in nested dictionaries, searches by name, updates a phone number, and converts the directory to JSON.

Example run:

```text
Contacts:
asha -> 9876543210
bob -> 9123456780
chen -> 9988776655

Found: Asha - 9876543210

Updated contacts:
asha -> 9876543210
bob -> 9000000000
chen -> 9988776655

JSON:
{
  "asha": {
    "name": "Asha",
    "phone": "9876543210"
  },
...
}
```

### How the POC works

1. `normalize_name()` converts a name to a dictionary key.
2. `find_contact()` uses `get()` to handle missing contacts safely.
3. `update_phone()` validates both the contact and phone number.
4. `format_contacts()` demonstrates a dictionary comprehension.
5. `main()` uses `json.dumps()` to serialize the contact directory.

Run it from the repository root:

```powershell
python 02-data-structures/day06-dictionary-contacts/main.py
```
