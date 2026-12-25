# Day 03: Strings & Text Manipulation

This lesson explains how Python stores and processes text. You will build a password strength validator and a log line parser.

## 1. String Indexing

A string is an ordered sequence of characters. Indexing starts at `0` from the left and `-1` from the right.

```python
text = "Python"
print(text[0])
print(text[-1])
```

Expected output:

```text
P
n
```

Indexing is useful when you need one specific character. It does not work for changing the character because strings are immutable.

Common mistakes:

- Using an index equal to the string length
- Forgetting that indexing begins at zero
- Trying to assign `text[0] = "J"`

Reading outside the available range raises `IndexError`.

## 2. String Slicing

Slicing extracts part of a string using `start:stop:step`.

```python
text = "Python"
print(text[0:3])
print(text[2:])
print(text[::-1])
```

Expected output:

```text
Pyt
thon
nohtyP
```

The stop index is excluded. Negative steps reverse the string.

Common mistakes:

- Expecting the stop index to be included
- Using an invalid step such as `0`
- Confusing slicing with indexing

## 3. F-strings

F-strings format text and variables using `f\"...\"` and `{}`.

```python
name = "Asha"
score = 95
print(f"{name} scored {score} marks")
print(f"Percentage: {score:.1f}%")
```

Expected output:

```text
Asha scored 95 marks
Percentage: 95.0%
```

Use f-strings for readable text and formatted numbers.

Common mistake: Forgetting the `f` prefix before the opening quote.

## 4. `split()`

`split()` separates text into a list using a separator.

```python
line = "2026-12-22 ERROR Database unavailable"
parts = line.split()
print(parts)
```

Expected output:

```text
['2026-12-22', 'ERROR', 'Database', 'unavailable']
```

With no argument, it splits on whitespace and removes extra empty sections.

```python
print("A,B,C".split(","))
```

Expected output:

```text
['A', 'B', 'C']
```

Common mistake: Splitting with the wrong separator or max count.

## 5. `join()`

`join()` combines a list of strings with a separator.

```python
words = ["Python", "is", "fun"]
print(" ".join(words))
```

Expected output:

```text
Python is fun
```

The separator calls `join()`, for example `" ".join(words)`. The values must all be strings.

Common mistake: Trying to join integers directly.

```python
" ".join([1, 2])  # TypeError
```

## 6. `strip()`

`strip()` removes whitespace or selected characters from both ends of a string.

```python
text = "  hello  "
print(text.strip())
print(text.lstrip())
print(text.rstrip())
```

Expected output:

```text
hello
hello
  hello
```

It is useful for cleaning user input. It does not remove characters in the middle.

Common mistake: Expecting `strip()` to change the original string.

## 7. `replace()`

`replace()` creates a new string with matching text substituted.

```python
text = "Welcome, User"
print(text.replace("User", "Asha"))
```

Expected output:

```text
Welcome, Asha
```

The original text remains unchanged.

Common mistake: Forgetting that replacement must match exact text and case unless the text is changed first.

## 8. `find()`

`find()` returns the starting index of a substring or `-1` when it is absent.

```python
text = "Learning Python"
print(text.find("Python"))
print(text.find("Java"))
```

Expected output:

```text
9
-1
```

Use `in` when only existence matters.

Common mistake: Checking `-1` incorrectly or assuming `find()` raises an error.

## 9. Case Methods

Python provides methods to change or inspect text case.

```python
text = "Python Basics"
print(text.lower())
print(text.upper())
print(text.title())
print(text.capitalize())
print(text.islower())
print(text.isupper())
```

Expected output:

```text
python basics
PYTHON BASICS
Python Basics
Python basics
False
False
```

Use `lower()` or `casefold()` for case-insensitive comparisons. `title()` capitalizes each word.

Common mistakes:

- Comparing two strings with different cases directly
- Expecting case methods to modify the original string
- Using `title()` for acronyms or names that need custom formatting

## 10. String Immutability

Strings cannot be changed in place. Operations return a new string.

```python
text = "python"
changed = text.replace("p", "P", 1)
print(text)
print(changed)
```

Expected output:

```text
python
Python
```

This prevents accidental changes and makes strings safe to reuse.

Common mistake: Writing `text.replace(...)` and expecting `text` itself to change.

## POC: Password Strength Validator & Log Line Parser

The POC checks a password for length, uppercase, lowercase, digits, and special characters. It also parses a log line into date, level, and message using string operations.

Example format:

```text
2026-12-22T10:30:00 ERROR Database unavailable
```

Example run:

```text
Enter a password: Strong@123
Password strength: Strong
Enter a log line: 2026-12-22T10:30:00 ERROR Database unavailable
Timestamp: 2026-12-22T10:30:00
Level: ERROR
Message: Database unavailable
```

### How the POC works

1. `check_password()` uses indexing indirectly and case methods to inspect password characters.
2. `len()` checks the minimum password length.
3. `any()` and membership checks verify uppercase, lowercase, digits, and special characters.
4. Missing rules are stored in a list and returned to `main()`.
5. `parse_log_line()` trims extra whitespace with `strip()`.
6. `split(" ", 2)` separates the timestamp, level, and remaining message.
7. `lower()` and `upper()` demonstrate case conversion and produce a normalized log level.
8. `main()` validates empty input and prints the parsing result or an error.

Run it from the repository root:

```powershell
python 01-fundamentals/day03-password-log-parser/main.py
```
