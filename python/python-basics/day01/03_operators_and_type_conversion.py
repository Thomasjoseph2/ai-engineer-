# =============================================================================
# DAY 01 - PART 3: Operators and Type Conversion
# =============================================================================
# Most operators are identical to JavaScript.
# Pay close attention to the ones that DIFFER — those are what interviewers ask.
# =============================================================================


# -----------------------------------------------------------------------------
# 1. ARITHMETIC OPERATORS
# -----------------------------------------------------------------------------

a = 17
b = 5

print(a + b)    # 22   — addition
print(a - b)    # 12   — subtraction
print(a * b)    # 85   — multiplication
print(a / b)    # 3.4  — TRUE division (always returns float)
print(a // b)   # 3    — FLOOR division (rounds DOWN to nearest integer)
print(a % b)    # 2    — modulo (remainder)
print(a ** b)   # 1419857 — exponentiation (17^5)

# JavaScript uses Math.pow(17, 5) or 17**5 (ES2016+). Python uses ** always.

# IMPORTANT: Floor division with negatives
print(-7 // 2)   # -4  NOT -3
# Floor division rounds toward NEGATIVE INFINITY, not toward zero.
# -7 / 2 = -3.5 → floor(-3.5) = -4

# JavaScript:
# Math.floor(-7 / 2) = -4  (same behavior)
# But: -7 / 2 | 0 = -3     (truncation toward zero — different!)


# -----------------------------------------------------------------------------
# 2. COMPARISON OPERATORS
# -----------------------------------------------------------------------------

x = 10
y = 20

print(x == y)   # False
print(x != y)   # True
print(x < y)    # True
print(x > y)    # False
print(x <= y)   # True
print(x >= y)   # False

# Python has CHAINED COMPARISONS — a clean Python feature:
age = 25
print(18 <= age <= 60)   # True — checks both conditions in one expression

# JavaScript equivalent (no chaining):
# age >= 18 && age <= 60


# -----------------------------------------------------------------------------
# 3. LOGICAL OPERATORS
# -----------------------------------------------------------------------------
# JavaScript: &&  ||  !
# Python:     and or  not

is_logged_in = True
has_permission = False

print(is_logged_in and has_permission)   # False
print(is_logged_in or has_permission)    # True
print(not is_logged_in)                  # False

# Python short-circuits just like JavaScript:
# In 'and': if first is falsy, second is never evaluated.
# In 'or':  if first is truthy, second is never evaluated.


# -----------------------------------------------------------------------------
# 4. IDENTITY OPERATORS
# -----------------------------------------------------------------------------

a = None
b = [1, 2, 3]

print(a is None)      # True  — correct way to check None
print(b is not None)  # True


# -----------------------------------------------------------------------------
# 5. MEMBERSHIP OPERATORS — Python's killer feature
# -----------------------------------------------------------------------------
# JavaScript doesn't have this natively. You'd use .includes() or 'in' for objects.

fruits = ["apple", "banana", "cherry"]
print("banana" in fruits)       # True
print("grape" not in fruits)    # True

# Works on strings too:
message = "Hello Python World"
print("Python" in message)      # True

# Works on dictionaries (checks keys):
user = {"name": "Thomas", "age": 25}
print("name" in user)           # True
print("email" in user)          # False


# -----------------------------------------------------------------------------
# 6. TRUTHY AND FALSY VALUES
# -----------------------------------------------------------------------------
# Python evaluates many things as True or False in a boolean context.
#
# FALSY in Python:
#   False, None, 0, 0.0, "", [], {}, set(), ()
#
# TRUTHY: Everything else

print(bool(0))       # False
print(bool(""))      # False
print(bool([]))      # False
print(bool({}))      # False
print(bool(None))    # False

print(bool(1))       # True
print(bool("hi"))    # True
print(bool([0]))     # True  — a list with one element, even if it's 0

# IMPORTANT DIFFERENCE from JavaScript:
# JavaScript: Boolean([]) = true,  Boolean({}) = true
# Python:     bool([])    = False, bool({})    = False
# Empty collections are FALSY in Python, TRUTHY in JavaScript!

# Common Python pattern — checking if a list is non-empty:
items = []
if not items:
    print("List is empty")

items = [1, 2, 3]
if items:
    print("List has items")

# This is more Pythonic than: if len(items) == 0


# -----------------------------------------------------------------------------
# 7. TYPE CONVERSION (CASTING)
# -----------------------------------------------------------------------------

# String to int:
age_str = "25"
age_int = int(age_str)
print(age_int + 5)   # 30

# String to float:
price_str = "99.99"
price_float = float(price_str)
print(price_float)   # 99.99

# Number to string:
count = 42
count_str = str(count)
print("Count: " + count_str)   # Count: 42

# To bool:
print(bool(0))       # False
print(bool(1))       # True
print(bool(""))      # False
print(bool("False")) # True  <-- TRICKY! Non-empty string is ALWAYS truthy

# TRICKY:
# int("25.5") raises ValueError — can't convert "25.5" directly to int
# Use: int(float("25.5")) → 25

try:
    int("25.5")
except ValueError as e:
    print(f"Error: {e}")

result = int(float("25.5"))
print(result)   # 25

# input() always returns a string — always convert when needed:
# age = int(input("Enter age: "))


# -----------------------------------------------------------------------------
# 8. INTERVIEW QUESTIONS TO REVIEW
# -----------------------------------------------------------------------------
# Q: What is the difference between / and //?
# A: / is true division (always returns float). // is floor division (rounds down).
#
# Q: What does -7 // 2 give?
# A: -4. Floor division rounds toward negative infinity.
#
# Q: What are falsy values in Python?
# A: False, None, 0, 0.0, "", [], {}, set(), ()
#
# Q: How does 'in' work with a dictionary?
# A: It checks keys, not values.
#
# Q: What does bool("False") return?
# A: True — it's a non-empty string.
# =============================================================================
