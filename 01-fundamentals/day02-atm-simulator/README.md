# Day 02: Control Flow & Loops

This lesson teaches Python how to make decisions and repeat actions. You will build an ATM simulator with PIN validation and account operations.

## 1. `if-elif-else`

`if`, `elif`, and `else` run different code based on conditions.

```python
balance = 500

if balance >= 1000:
    print("High balance")
elif balance >= 100:
    print("Standard balance")
else:
    print("Low balance")
```

Expected output:

```text
Standard balance
```

Python checks conditions from top to bottom and runs the first matching branch. Indentation determines which lines belong to a branch.

Common mistakes:

- Using `=` instead of `==` in a condition
- Forgetting to indent the body
- Expecting every `if` to run instead of only the first matching branch

## 2. Nested Conditions

A nested condition is an `if` statement inside another `if` statement.

```python
pin_correct = True
balance = 200

if pin_correct:
    if balance >= 100:
        print("Withdrawal allowed")
    else:
        print("Insufficient balance")
else:
    print("Incorrect PIN")
```

Expected output:

```text
Withdrawal allowed
```

Nested conditions are useful when a second decision depends on the first decision. Too many nested levels can make code difficult to read.

Common mistakes:

- Incorrect indentation placing code outside the inner branch
- Repeating conditions that could be combined with `and`
- Forgetting an `else` for the inner condition

## 3. `for` Loops

A `for` loop visits each item in a sequence.

```python
names = ["Asha", "Ravi", "Meera"]

for name in names:
    print(name)
```

Expected output:

```text
Asha
Ravi
Meera
```

It is useful when you already know which collection to visit or how many items it contains.

Common mistakes:

- Changing the collection while looping over it
- Using an incorrect variable name inside the body
- Forgetting the indentation

## 4. `while` Loops

A `while` loop repeats while its condition remains `True`.

```python
attempt = 1

while attempt <= 3:
    print("Attempt", attempt)
    attempt = attempt + 1
```

Expected output:

```text
Attempt 1
Attempt 2
Attempt 3
```

A `while` loop is useful when repetition depends on user input or changing state rather than a fixed collection.

Common mistakes:

- Forgetting to update the loop variable
- Creating an infinite loop
- Using a condition that never becomes `False`

## 5. `range()`

`range()` creates a sequence of integer values for use in a `for` loop.

```python
for number in range(1, 4):
    print(number)
```

Expected output:

```text
1
2
3
```

`range(start, stop, step)` includes `start` but excludes `stop`.

```python
print(list(range(0, 10, 2)))
```

Expected output:

```text
[0, 2, 4, 6, 8]
```

Common mistake: Expecting the `stop` value to be included.

## 6. `break`

`break` immediately exits the closest loop.

```python
for number in range(1, 6):
    if number == 3:
        break
    print(number)
```

Expected output:

```text
1
2
```

Use `break` when a successful search or exit condition has been reached.

Common mistake: Using `break` outside a loop.

## 7. `continue`

`continue` skips the rest of the current loop iteration and starts the next one.

```python
for number in range(1, 5):
    if number == 2:
        continue
    print(number)
```

Expected output:

```text
1
3
4
```

Use `continue` to skip invalid or unwanted values.

Common mistake: Forgetting that `continue` does not exit the entire loop.

## 8. `pass`

`pass` is a placeholder that does nothing. It is useful while designing code.

```python
if 1 == 1:
    pass

print("Program continues")
```

Expected output:

```text
Program continues
```

Do not leave `pass` permanently in finished logic unless no action is intentionally required.

Common mistake: Treating `pass` as a replacement for `break` or `continue`.

## 9. Loop `else`

A loop `else` block runs only when the loop finishes normally. It does not run after `break`.

```python
for number in range(1, 4):
    if number == 10:
        break
else:
    print("No matching number found")
```

Expected output:

```text
No matching number found
```

Common mistakes:

- Expecting loop `else` to run after `break`
- Confusing loop `else` with `else` belonging to `if`
- Using loop `else` when a simple found/not-found flag is clearer

## POC: ATM / Banking Menu Simulator

The POC starts with a fixed PIN. The user gets three attempts. After login, a menu allows balance checking, deposits, and withdrawals. Invalid amounts and withdrawals above the balance are handled without crashing.

Example run:

```text
Enter PIN: 1234
ATM Menu
1. Check balance
2. Deposit
3. Withdraw
4. Exit
Choose an option: 2
Enter deposit amount: 500
New balance: 5500.00
```

### How the POC works

1. `authenticate()` uses `for attempt in range(1, 4)` to provide exactly three PIN attempts.
2. If the PIN matches, `return True` exits the function immediately.
3. If all attempts fail, loop `else` prints an account lock message.
4. `main()` starts with `while True`, so the menu keeps showing until the user chooses exit.
5. `if-elif-else` chooses the operation from the user's menu input.
6. Nested conditions check that deposit and withdrawal amounts are valid.
7. `continue` restarts the menu after an invalid choice or amount.
8. `break` ends the menu loop when the user chooses exit.
9. `pass` appears in the placeholder function to show where an intentionally empty action could be used.

Run it from the repository root:

```powershell
python 01-fundamentals/day02-atm-simulator/main.py
```