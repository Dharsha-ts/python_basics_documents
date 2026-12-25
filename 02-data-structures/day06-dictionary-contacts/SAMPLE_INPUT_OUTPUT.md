# Day 06: Sample Input and Output

This POC does not read keyboard input. It demonstrates dictionary operations with a fixed contact directory.

## Input Data

```python
contacts = {
    "asha": {"name": "Asha", "phone": "9876543210", "email": "asha@example.com"},
    "bob": {"name": "Bob", "phone": "9123456780", "email": "bob@example.com"},
    "chen": {"name": "Chen", "phone": "9988776655", "email": "chen@example.com"},
}
```

Search: `Asha`

Update: `Bob`, `9000000000`

## Expected Output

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
    "phone": "9876543210",
    "email": "asha@example.com"
  },
  "bob": {
    "name": "Bob",
    "phone": "9000000000",
    "email": "bob@example.com"
  },
  "chen": {
    "name": "Chen",
    "phone": "9988776655",
    "email": "chen@example.com"
  }
}
```
