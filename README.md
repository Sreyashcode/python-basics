# Python Basics & Control Flow Course

This repository contains learning modules for Python basics, covering fundamental data types, operations, and control flow structures.

---

## Module 1: Python Basics

### 1. Variables & Data Types (int, float, str, bool)

A variable is a name that points to a value stored in memory. Python figures out the type automatically based on the value you assign — you never declare a type explicitly.

- `int` — whole numbers (positive or negative), no decimal point
- `float` — numbers with a decimal point
- `str` — text, wrapped in quotes
- `bool` — `True` or `False`

```python
age = 25          # int
price = 19.99      # float
name = "Alice"      # str
is_active = True    # bool

print(type(age))    # <class 'int'>
print(type(price))  # <class 'float'>
print(type(name))   # <class 'str'>
print(type(is_active))  # <class 'bool'>
```

---

### 2. Type Casting / Conversion

Type casting converts a value from one type to another using functions like `int()`, `float()`, `str()`, and `bool()`.

```python
# String to number
age_str = "25"
age_num = int(age_str)        # 25 (int)

# Int to float
whole = 10
decimal = float(whole)        # 10.0

# Number to string
score = 95
score_str = str(score)        # "95"

# Casting to bool
print(bool(0))      # False
print(bool(1))      # True
print(bool(""))      # False (empty string)
print(bool("hi"))    # True (non-empty string)

# Common pitfall: this will raise an error
# int("hello")  # ValueError: invalid literal for int()
```

---

### 3. Arithmetic, Comparison & Logical Operators

**Arithmetic operators** perform math:

```python
a, b = 10, 3
print(a + b)   # 13  (addition)
print(a - b)   # 7   (subtraction)
print(a * b)   # 30  (multiplication)
print(a / b)   # 3.333... (true division, returns float)
print(a // b)  # 3   (floor division, drops remainder)
print(a % b)   # 1   (modulus, remainder)
print(a ** b)  # 1000 (exponent: 10 to the power 3)
```

**Comparison operators** compare two values and return a bool:

```python
print(5 == 5)   # True (equal to)
print(5 != 3)   # True (not equal to)
print(5 > 3)    # True (greater than)
print(5 < 3)    # False (less than)
print(5 >= 5)   # True (greater than or equal to)
print(5 <= 4)   # False (less than or equal to)
```

**Logical operators** combine boolean expressions:

```python
age = 20
has_id = True

print(age >= 18 and has_id)   # True (both must be True)
print(age >= 18 or has_id)    # True (at least one True)
print(not has_id)             # False (flips the boolean)
```

---

### 4. print() and f-strings

`print()` displays output to the console. f-strings (formatted string literals) let you embed variables and expressions directly inside a string using `f"..."` and curly braces `{}`.

```python
name = "Sam"
age = 30

# Basic print
print("Hello, world!")

# Printing multiple items (separated by a space by default)
print("Name:", name, "Age:", age)

# f-string — cleaner and more readable
print(f"Hello, {name}! You are {age} years old.")

# f-strings can hold expressions, not just variables
print(f"Next year you'll be {age + 1}.")

# Formatting numbers (e.g., 2 decimal places)
price = 19.999
print(f"Price: ${price:.2f}")   # Price: $20.00
```

---

### 5. input() and Basic I/O

`input()` pauses the program and waits for the user to type something. It always returns a **string**, so you need to cast it if you need a number.

```python
name = input("What is your name? ")
print(f"Hello, {name}!")

# input() always returns a string — cast it for math
age_str = input("How old are you? ")
age = int(age_str)
print(f"Next year you'll be {age + 1}.")

# Combined in one line
height = float(input("Enter your height in meters: "))
print(f"Your height is {height} m.")
```

---

## Module 2: Control Flow

### 6. if / elif / else Statements

These let your program make decisions and run different code depending on a condition. Python uses indentation (not braces) to define each block.

```python
score = 75

if score >= 90:
    print("Grade: A")
elif score >= 70:
    print("Grade: B")
elif score >= 50:
    print("Grade: C")
else:
    print("Grade: F")

# Output: Grade: B
```

---

### 7. for Loops

A `for` loop iterates over a sequence (like a list, string, or range), running the loop body once per item.

```python
fruits = ["apple", "banana", "cherry"]

for fruit in fruits:
    print(fruit)
# apple
# banana
# cherry

# Looping over a string
for letter in "abc":
    print(letter)
# a
# b
# c

# Looping with index using enumerate()
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")
# 0: apple
# 1: banana
# 2: cherry
```

---

### 8. while Loops

A `while` loop runs as long as a condition stays `True`. You're responsible for making sure the condition eventually becomes `False`, or the loop never ends.

```python
count = 0

while count < 5:
    print(f"Count is {count}")
    count += 1   # without this, the loop runs forever

# Count is 0
# Count is 1
# Count is 2
# Count is 3
# Count is 4

# while loop driven by user input
answer = ""
while answer != "quit":
    answer = input("Type 'quit' to exit: ")
print("Goodbye!")
```

---

### 9. break, continue, pass

These keywords control the flow inside loops:

- `break` — exits the loop immediately
- `continue` — skips the rest of the current iteration and moves to the next
- `pass` — does nothing; a placeholder so the code stays syntactically valid

```python
# break — stop the loop early
for num in range(10):
    if num == 5:
        break
    print(num)
# 0 1 2 3 4

# continue — skip even numbers
for num in range(6):
    if num % 2 == 0:
        continue
    print(num)
# 1 3 5

# pass — placeholder, e.g. for unfinished code
for num in range(3):
    if num == 1:
        pass   # TODO: handle this case later
    print(num)
# 0 1 2
```

---

### 10. Range-Based Iteration

`range()` generates a sequence of numbers, commonly used with `for` loops when you need to repeat something a set number of times or iterate by index.

```python
# range(stop) — 0 up to (not including) stop
for i in range(5):
    print(i)
# 0 1 2 3 4

# range(start, stop) — start up to (not including) stop
for i in range(2, 6):
    print(i)
# 2 3 4 5

# range(start, stop, step)
for i in range(0, 10, 2):
    print(i)
# 0 2 4 6 8

# Counting backwards
for i in range(5, 0, -1):
    print(i)
# 5 4 3 2 1
```

---

## How to Run

You can run the python modules directly:
```bash
python module1_basics.py
python module2_control_flow.py
```
