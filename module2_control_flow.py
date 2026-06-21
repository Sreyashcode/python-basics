import sys

print("--- Section 6: if / elif / else Statements ---")
score = 75

if score >= 90:
    print("Grade: A")
elif score >= 70:
    print("Grade: B")
elif score >= 50:
    print("Grade: C")
else:
    print("Grade: F")

print("\n--- Section 7: for Loops ---")
fruits = ["apple", "banana", "cherry"]

print("Looping over a list:")
for fruit in fruits:
    print(fruit)

print("\nLooping over a string:")
for letter in "abc":
    print(letter)

print("\nLooping with index using enumerate():")
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

print("\n--- Section 8: while Loops ---")
count = 0

print("Basic while loop:")
while count < 5:
    print(f"Count is {count}")
    count += 1

print("\nwhile loop driven by user input:")
if not sys.stdin.isatty():
    print("[Non-interactive mode detected: simulating user typing 'quit']")
    # Simulating the while loop condition
    answer = "quit"
    print(f"Type 'quit' to exit: {answer}")
    print("Goodbye!")
else:
    answer = ""
    while answer != "quit":
        answer = input("Type 'quit' to exit: ")
    print("Goodbye!")

print("\n--- Section 9: break, continue, pass ---")
print("break example (stops at 5):")
for num in range(10):
    if num == 5:
        break
    print(num)

print("\ncontinue example (skips even numbers):")
for num in range(6):
    if num % 2 == 0:
        continue
    print(num)

print("\npass example (placeholder):")
for num in range(3):
    if num == 1:
        pass   # TODO: handle this case later
    print(num)

print("\n--- Section 10: Range-Based Iteration ---")
print("range(5):")
for i in range(5):
    print(i)

print("\nrange(2, 6):")
for i in range(2, 6):
    print(i)

print("\nrange(0, 10, 2):")
for i in range(0, 10, 2):
    print(i)

print("\nCounting backwards: range(5, 0, -1):")
for i in range(5, 0, -1):
    print(i)
