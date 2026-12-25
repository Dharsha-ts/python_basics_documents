# Day 05: Tuples & Sets

This lesson teaches tuples for fixed ordered data and sets for unique values. You will build a duplicate record cleaner and tag comparison tool.

## 1. Tuple Immutability

A tuple stores an ordered collection, but its values cannot be changed after creation.

```python
point = (10, 20)
print(point)
print(point[0])
```

Expected output:

```text
(10, 20)
10
```

Use tuples for fixed data such as coordinates, database rows, or a fixed set of fields.

Common mistakes:

- Trying to use `append()` or `insert()` on a tuple
- Trying to assign `point[0] = 15`
- Assuming a tuple always contains two values

## 2. Tuple Packing

Packing means storing several values in one tuple.

```python
student = "Asha", 20, "Python"
print(student)
print(type(student).__name__)
```

Expected output:

```text
('Asha', 20, 'Python')
tuple
```

Parentheses are optional when packing values.

Common mistake: Forgetting a trailing comma for a one-item tuple.

```python
one_item = ("Python")
print(type(one_item).__name__)  # str

correct = ("Python",)
print(type(correct).__name__)  # tuple
```

## 3. Tuple Unpacking

Unpacking assigns tuple values to separate variables.

```python
student = ("Asha", 20)
name, age = student
print(name)
print(age)
```

Expected output:

```text
Asha
20
```

The number of variables must match the number of tuple values unless `*` is used.

```python
first, *rest = (10, 20, 30)
print(first)
print(rest)
```

Expected output:

```text
10
[20, 30]
```

Common mistakes:

- Providing too few or too many variables
- Confusing unpacking with indexing
- Expecting the starred variable to be a tuple instead of a list

## 4. Named Tuple Basics

`namedtuple` creates tuple-like objects with named fields.

```python
from collections import namedtuple

Person = namedtuple("Person", ["name", "age"])
person = Person("Asha", 20)

print(person.name)
print(person.age)
print(person)
```

Expected output:

```text
Asha
20
Person(name='Asha', age='20')
```

Named tuples provide readable attribute access while remaining tuples.

Common mistake: Changing `person.name` directly, because named tuples are immutable.

## 5. Set Uniqueness

A set stores unique, unordered values.

```python
tags = {"python", "coding", "python"}
print(tags)
print(len(tags))
```

Output order may vary:

```text
{'coding', 'python'}
2
```

Sets remove duplicates automatically. Set items must be hashable.

Common mistakes:

- Expecting set values in insertion order
- Trying to access an item with `tags[0]`
- Adding a list or dictionary as a set item

## 6. Set Union

Union combines values from both sets. Duplicates appear once.

```python
left = {"python", "api"}
right = {"api", "testing"}
print(left | right)
print(left.union(right))
```

Output order may vary:

```text
{'python', 'api', 'testing'}
{'python', 'api', 'testing'}
```

Use union to collect all unique values from multiple datasets.

## 7. Set Intersection

Intersection returns values found in both sets.

```python
left = {"python", "api", "backend"}
right = {"python", "testing", "backend"}
print(left & right)
print(left.intersection(right))
```

Output order may vary:

```text
{'python', 'backend'}
{'python', 'backend'}
```

Common mistake: Using intersection when union or difference is intended.

## 8. Set Difference

Difference returns values in one set but not in the other.

```python
left = {"python", "api"}
right = {"api", "testing"}
print(left - right)
print(right - left)
```

Output order may vary:

```text
{'python'}
{'testing'}
```

Set difference is directional. `left - right` is not always equal to `right - left`.

## 9. Set Comprehensions

A set comprehension creates unique values using a compact loop.

```python
numbers = [1, 2, 2, 3, 4]
even_numbers = {number for number in numbers if number % 2 == 0}
print(even_numbers)
```

Output order may vary:

```text
{2, 4}
```

The syntax is `{output_expression for item in iterable if condition}`.

Common mistake: Expecting set comprehensions to preserve duplicate or insertion order.

## POC: Duplicate Record Cleaner & Tag Comparison

The POC removes duplicate and whitespace-heavy records, then compares tags between two datasets.

Example run:

```text
Cleaned records:
alice
bob
charlie

Common tags:
python
api

Unique to first dataset:
backend

Unique to second dataset:
testing
```

### How the POC works

1. `clean_records()` converts each record to lowercase and removes leading/trailing spaces.
2. Empty records are removed with a list comprehension.
3. `dict.fromkeys()` preserves the first occurrence while removing duplicates.
4. `tuple` packing and unpacking demonstrate fixed record storage.
5. `namedtuple` stores a tag dataset with a name and set.
6. `compare_tags()` uses `&`, `-`, and `|` for intersection and differences.
7. `set` comprehensions normalize and collect tags.
8. `main()` prints sorted results so set output has a stable display order.

Run it from the repository root:

```powershell
python 02-data-structures/day05-duplicate-cleaner/main.py
```
