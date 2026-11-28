# =============================================================================
# DAY 01 - PART 5: Input, Output, Conditions, and Loops
# =============================================================================


# -----------------------------------------------------------------------------
# 1. OUTPUT — print()
# -----------------------------------------------------------------------------

print("Hello World")

# Multiple values — print separates them with a space by default:
print("Name:", "Thomas", "Age:", 25)   # Name: Thomas Age: 25

# Change separator:
print("2024", "11", "28", sep="-")     # 2024-11-28

# Change end (default is newline):
print("Loading", end="")
print("...")   # Loading...

# Printing with format:
name = "Thomas"
age = 25
print(f"Name: {name}, Age: {age}")


# -----------------------------------------------------------------------------
# 2. INPUT
# -----------------------------------------------------------------------------
# input() ALWAYS returns a string — this is a common source of bugs!

# name = input("Enter your name: ")
# age = int(input("Enter your age: "))    # Must convert to int
# price = float(input("Enter price: "))   # Must convert to float

# Example of what happens without conversion:
age_str = "25"
# print(age_str + 5)   # TypeError: can only concatenate str to str

age_int = int(age_str)
print(age_int + 5)    # 30


# -----------------------------------------------------------------------------
# 3. CONDITIONAL STATEMENTS
# -----------------------------------------------------------------------------
# Python uses if / elif / else  (elif = else if in JavaScript)
# NO parentheses needed. Colon (:) ends the condition. Indent the body.

age = 20

if age >= 18:
    print("Adult")
elif age >= 13:
    print("Teenager")
else:
    print("Child")

# JavaScript:
# if (age >= 18) {
#     console.log("Adult");
# } else if (age >= 13) {
#     console.log("Teenager");
# } else {
#     console.log("Child");
# }

# CHAINED COMPARISONS — Python-only feature:
score = 75
if 60 <= score <= 90:
    print("Pass with average marks")

# TERNARY / ONE-LINE IF:
# JavaScript: const label = age >= 18 ? "Adult" : "Minor";
# Python:
label = "Adult" if age >= 18 else "Minor"
print(label)


# -----------------------------------------------------------------------------
# 4. FOR LOOP — with range()
# -----------------------------------------------------------------------------

# range(stop)       → 0, 1, 2, ..., stop-1
# range(start,stop) → start, start+1, ..., stop-1
# range(start,stop,step) → start, start+step, ...

for i in range(5):
    print(i, end=" ")   # 0 1 2 3 4
print()

for i in range(1, 6):
    print(i, end=" ")   # 1 2 3 4 5
print()

for i in range(0, 10, 2):
    print(i, end=" ")   # 0 2 4 6 8
print()

# Counting DOWN:
for i in range(5, 0, -1):
    print(i, end=" ")   # 5 4 3 2 1
print()


# -----------------------------------------------------------------------------
# 5. LOOPING OVER COLLECTIONS
# -----------------------------------------------------------------------------

fruits = ["apple", "banana", "cherry"]

# Basic loop:
for fruit in fruits:
    print(fruit)

# With INDEX using enumerate():
# JavaScript: fruits.forEach((fruit, index) => ...)
# Python:
for index, fruit in enumerate(fruits):
    print(index, fruit)

# Start index at 1:
for index, fruit in enumerate(fruits, start=1):
    print(index, fruit)


# -----------------------------------------------------------------------------
# 6. ZIP — loop over two lists simultaneously
# -----------------------------------------------------------------------------

names = ["Thomas", "John", "Alex"]
ages  = [25, 26, 27]

for name, age in zip(names, ages):
    print(f"{name} is {age} years old")

# JavaScript: names.forEach((name, i) => console.log(name, ages[i]))
# Python zip() is cleaner.

# zip stops at the SHORTER list:
a = [1, 2, 3]
b = [10, 20]
for x, y in zip(a, b):
    print(x, y)   # (1,10) (2,20) — 3 is never reached


# -----------------------------------------------------------------------------
# 7. WHILE LOOP
# -----------------------------------------------------------------------------

count = 1
while count <= 5:
    print(count, end=" ")
    count += 1
print()

# Note: Python has no ++ operator. Use count += 1.

# Be careful with infinite loops:
# while True:
#     data = input("Enter data (q to quit): ")
#     if data == "q":
#         break
#     print(f"You entered: {data}")


# -----------------------------------------------------------------------------
# 8. BREAK AND CONTINUE
# -----------------------------------------------------------------------------

# break — exit the loop immediately:
for i in range(10):
    if i == 5:
        break
    print(i, end=" ")   # 0 1 2 3 4
print()

# continue — skip current iteration:
for i in range(5):
    if i == 2:
        continue
    print(i, end=" ")   # 0 1 3 4
print()

# FOR-ELSE — Python-only feature (rarely seen in JS):
# The else block runs only if the loop completed WITHOUT hitting a break.
for i in range(5):
    if i == 10:   # never true
        break
else:
    print("Loop completed normally")

# This is useful for search patterns — if you break out, the else doesn't run.
target = 7
for i in range(5):
    if i == target:
        print("Found!")
        break
else:
    print("Not found")   # This runs because 7 is not in range(5)


# -----------------------------------------------------------------------------
# 9. INTERVIEW QUESTIONS TO REVIEW
# -----------------------------------------------------------------------------
# Q: What does range(1, 5) produce?
# A: 1, 2, 3, 4  (stop is exclusive)
#
# Q: What does enumerate() do?
# A: Wraps an iterable and yields (index, value) pairs.
#
# Q: What does zip() do?
# A: Pairs up elements from two or more iterables. Stops at shortest.
#
# Q: What is the difference between break and continue?
# A: break exits the loop. continue skips to the next iteration.
#
# Q: What is for-else in Python?
# A: The else clause runs if the loop finished without a break statement.
# =============================================================================
