import sys

print("--- Section 1: Variables & Data Types ---")
age = 25          # int
price = 19.99      # float
name = "Alice"      # str
is_active = True    # bool

print(type(age))    # <class 'int'>
print(type(price))  # <class 'float'>
print(type(name))   # <class 'str'>
print(type(is_active))  # <class 'bool'>

print("\n--- Section 2: Type Casting / Conversion ---")
# String to number
age_str = "25"
age_num = int(age_str)        # 25 (int)
print(f"String to int: {age_num} (type: {type(age_num)})")

# Int to float
whole = 10
decimal = float(whole)        # 10.0
print(f"Int to float: {decimal} (type: {type(decimal)})")

# Number to string
score = 95
score_str = str(score)        # "95"
print(f"Number to string: {score_str!r} (type: {type(score_str)})")

# Casting to bool
print("bool(0):", bool(0))      # False
print("bool(1):", bool(1))      # True
print("bool(''):", bool(""))      # False (empty string)
print("bool('hi'):", bool("hi"))    # True (non-empty string)

print("\n--- Section 3: Arithmetic, Comparison & Logical Operators ---")
a, b = 10, 3
print("a + b =", a + b)   # 13
print("a - b =", a - b)   # 7
print("a * b =", a * b)   # 30
print("a / b =", a / b)   # 3.333...
print("a // b =", a // b)  # 3
print("a % b =", a % b)   # 1
print("a ** b =", a ** b)  # 1000

print("5 == 5:", 5 == 5)
print("5 != 3:", 5 != 3)
print("5 > 3:", 5 > 3)
print("5 < 3:", 5 < 3)
print("5 >= 5:", 5 >= 5)
print("5 <= 4:", 5 <= 4)

age = 20
has_id = True
print("age >= 18 and has_id:", age >= 18 and has_id)
print("age >= 18 or has_id:", age >= 18 or has_id)
print("not has_id:", not has_id)

print("\n--- Section 4: print() and f-strings ---")
name = "Sam"
age = 30

# Basic print
print("Hello, world!")

# Printing multiple items
print("Name:", name, "Age:", age)

# f-string
print(f"Hello, {name}! You are {age} years old.")

# Expressions in f-strings
print(f"Next year you'll be {age + 1}.")

# Formatting numbers
price = 19.999
print(f"Price: ${price:.2f}")

print("\n--- Section 5: input() and Basic I/O ---")
# Check if running in an interactive terminal or a script runner
if not sys.stdin.isatty():
    print("[Non-interactive mode detected: using simulated inputs]")
    
    def simulated_input(prompt, value):
        print(f"{prompt}{value}")
        return value

    name = simulated_input("What is your name? ", "Sam")
    print(f"Hello, {name}!")

    age_str = simulated_input("How old are you? ", "30")
    age = int(age_str)
    print(f"Next year you'll be {age + 1}.")

    height_str = simulated_input("Enter your height in meters: ", "1.75")
    height = float(height_str)
    print(f"Your height is {height} m.")
else:
    name = input("What is your name? ")
    print(f"Hello, {name}!")

    age_str = input("How old are you? ")
    age = int(age_str)
    print(f"Next year you'll be {age + 1}.")

    height = float(input("Enter your height in meters: "))
    print(f"Your height is {height} m.")
