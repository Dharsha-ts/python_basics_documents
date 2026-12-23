# Day 01: Variables, Data Types & Operators

This lesson teaches the basic building blocks used by every Python program. You will also build a CLI unit and currency converter.

## 1. Variables

A variable is a name that stores a value.

```python
age = 25
name = "Asha"
```

Expected output:

```text
No output is printed until you use print().
```

`=` assigns a value; it is not a comparison. Use meaningful names and do not put spaces or special characters in variable names.

Common mistakes:

- Writing `if age = 25:` instead of `if age == 25:`
- Reusing a variable name before assigning it
- Assuming a variable can hold the same type forever

## 2. Integer (`int`)

An `int` stores a whole number without a decimal point.

```python
count = 3
print(count)
```

Expected output:

```text
3
```

Common mistakes:

- Writing `1,000` as a Python integer
- Trying to use a decimal in an integer when an `float` is needed

## 3. Floating-Point Number (`float`)

A `float` stores a number with a decimal point.

```python
temperature = 36.5
print(temperature)
```

Expected output:

```text
36.5
```

Decimal calculations can produce small rounding differences. Format output with `:.2f` when only two decimal places are needed.

## 4. String (`str`)

A `str` stores text inside single or double quotes.

```python
message = "Hello"
print(message)
```

Expected output:

```text
Hello
```

Strings can be indexed and sliced, and they can be joined or repeated. Combining a string directly with a number causes an error.

```python
print("Value: " + str(10))
```

Common mistake:

```python
print("Value: " + 10)  # TypeError
```

## 5. Boolean (`bool`)

A `bool` stores exactly `True` or `False`.

```python
is_ready = True
print(is_ready)
```

Expected output:

```text
True
```

In Python, Boolean values start with uppercase letters. Use Booleans for conditions and decisions.

## 6. `NoneType`

`None` means "no value" or "not set". It is the only value of `NoneType`.

```python
result = None
print(result)
print(type(result).__name__)
```

Expected output:

```text
None
NoneType
```

Common mistake: Treating `None` as `0` or `False`. Use `is None` when checking for it.

## 7. Type Casting

Type casting converts a value to another type.

```python
text = "12"
number = int(text)
print(number + 3)
print(float("2.5"))
print(str(100))
print(bool(""))
```

Expected output:

```text
15
2.5
100
False
```

Use `int()`, `float()`, `str()`, and `bool()`. Converting invalid text raises `ValueError`.

```python
int("hello")  # ValueError
```

An empty string becomes `False` with `bool("")`; most non-empty strings become `True`.

## 8. Arithmetic Operators

Arithmetic operators perform calculations.

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` | Addition | `7 + 2` | `9` |
| `-` | Subtraction | `7 - 2` | `5` |
| `*` | Multiplication | `7 * 2` | `14` |
| `/` | Division | `7 / 2` | `3.5` |
| `//` | Floor division | `7 // 2` | `3` |
| `%` | Remainder | `7 % 2` | `1` |
| `**` | Power | `2 ** 3` | `8` |

```python
print(7 + 2)
print(7 / 2)
```

Expected output:

```text
9
3.5
```

Division by zero raises `ZeroDivisionError`.

## 9. Comparison Operators

Comparison operators compare values and return `True` or `False`.

```python
print(10 > 5)
print(10 == 10)
print(10 != 5)
```

Expected output:

```text
True
True
True
```

Other operators are `<`, `<=`, `>=`, and `==`. A common mistake is using `=` instead of `==`.

## 10. Logical Operators

`and`, `or`, and `not` combine Boolean conditions.

```python
age = 20
has_id = True

print(age >= 18 and has_id)
print(age < 18 or has_id)
print(not has_id)
```

Expected output:

```text
True
True
False
```

Common mistake: Using `and` or `or` for word-form conditions instead of Python syntax.

## 11. Bitwise Operators

Bitwise operators work on the binary representation of integers.

```python
print(5 & 3)
print(5 | 3)
print(5 << 1)
```

Expected output:

```text
1
7
10
```

The operators include `&`, `|`, `^`, `~`, `<<`, and `>>`. Beginners commonly confuse `&` with logical `and` and `|` with logical `or`.

## 12. Identity Operator (`is`)

`is` checks whether two names refer to the exact same object. Use `==` to compare values.

```python
value = None
print(value is None)
print(1000 == 1000)
```

Expected output:

```text
True
True
```

Do not use `is` for normal number or string value comparison. Avoid small integer and interned string assumptions.

## 13. Membership Operator (`in`)

`in` checks whether a value exists inside a sequence or collection.

```python
text = "python"
print("p" in text)
print("java" not in text)
```

Expected output:

```text
True
True
```

`in` also works with lists, tuples, dictionaries, and sets. Check keys when testing a dictionary by default.

## POC: CLI Unit & Currency Converter

The program asks the user to choose unit conversion or currency conversion. Unit conversion supports meters/kilometers, grams/kilograms, and Celsius/Fahrenheit. Currency conversion uses a fixed USD-to-INR rate.

Example run:

```text
Unit & Currency Converter
1. Unit conversion
2. Currency conversion
Choose an option: 2
Amount: 10
From currency (USD/INR): USD
To currency: INR
Result: 835.00 INR
```

### How the POC works

1. The script imports no external packages.
2. `convert_units()` receives a number and source/target units, then checks supported unit pairs.
3. Celsius and Fahrenheit use special formulas; the other unit pairs use a factor dictionary.
4. `convert_currency()` converts between USD and INR using the fixed exchange rate.
5. `get_number()` repeatedly asks for input until the user enters a valid non-negative number.
6. `main()` asks for the converter choice and prints a formatted result.
7. `try/except` catches invalid numbers and unsupported conversion pairs.

Run it from the repository root:

```powershell
python 01-fundamentals/day01-unit-converter/main.py
```