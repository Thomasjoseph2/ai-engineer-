# =============================================================================
# DAY 01 - PART 6: Functions (Basics)
# =============================================================================
# Advanced functions (closures, *args, **kwargs, decorators) are on Day 4.
# Today: get comfortable with the fundamentals.
# =============================================================================


# -----------------------------------------------------------------------------
# 1. DEFINING A FUNCTION
# -----------------------------------------------------------------------------
# def keyword. Colon at end. Body is indented. No curly braces.

def greet(name):
    return f"Hello, {name}!"

result = greet("Thomas")
print(result)   # Hello, Thomas!

# JavaScript:
# function greet(name) { return `Hello, ${name}!`; }
# const greet = (name) => `Hello, ${name}!`;


# -----------------------------------------------------------------------------
# 2. DEFAULT PARAMETERS
# -----------------------------------------------------------------------------

def greet(name="Guest"):
    return f"Hello, {name}!"

print(greet())          # Hello, Guest!
print(greet("Thomas"))  # Hello, Thomas!

# Default values are assigned at function DEFINITION time — important!


# -----------------------------------------------------------------------------
# 3. MULTIPLE RETURN VALUES
# -----------------------------------------------------------------------------
# Python functions can return multiple values as a tuple.

def calculate(a, b):
    return a + b, a * b    # returns a tuple (sum, product)

addition, multiplication = calculate(10, 5)
print(addition)        # 15
print(multiplication)  # 50

# This is called UNPACKING. We'll cover it more on Day 3.

# If you don't unpack:
result = calculate(10, 5)
print(result)          # (15, 50) — it's a tuple
print(result[0])       # 15


# -----------------------------------------------------------------------------
# 4. VARIABLE SCOPE — where can a variable be accessed?
# -----------------------------------------------------------------------------

x = 10   # global scope

def show():
    print(x)   # can READ global variables

show()   # 10

# To MODIFY a global variable inside a function, use 'global':
count = 0

def increment():
    global count
    count += 1

increment()
increment()
print(count)   # 2

# TIP: Avoid global variables in real code — use return values instead.
# global is a code smell in most cases. Understand it for interviews.


# -----------------------------------------------------------------------------
# 5. THE MUTABLE DEFAULT ARGUMENT TRAP — very common interview question!
# -----------------------------------------------------------------------------

# BAD — don't do this:
def add_item_bad(item, items=[]):
    items.append(item)
    return items

print(add_item_bad(1))   # [1]
print(add_item_bad(2))   # [1, 2]  <-- NOT [2]! The list was reused!
print(add_item_bad(3))   # [1, 2, 3]

# WHY? Because the default [] is created ONCE when the function is defined.
# Every call that uses the default shares the SAME list object.

# GOOD — use None as the default, create a new list inside:
def add_item_good(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items

print(add_item_good(1))   # [1]
print(add_item_good(2))   # [2]  — fresh list each time!
print(add_item_good(3))   # [3]


# -----------------------------------------------------------------------------
# 6. DOCSTRINGS — how Python documents functions
# -----------------------------------------------------------------------------

def reverse_string(text):
    """
    Reverses a string character by character.

    Args:
        text (str): The string to reverse.

    Returns:
        str: The reversed string.
    """
    result = ""
    for i in range(len(text) - 1, -1, -1):
        result += text[i]
    return result

print(reverse_string("hello"))   # olleh
print(reverse_string.__doc__)    # prints the docstring


# -----------------------------------------------------------------------------
# 7. INTERVIEW QUESTIONS TO REVIEW
# -----------------------------------------------------------------------------
# Q: Can a Python function return multiple values?
# A: Yes. It returns them as a tuple, which you can unpack.
#
# Q: What is the mutable default argument trap?
# A: When a mutable object (like a list) is used as a default parameter,
#    it is created once and shared across all calls. Use None instead.
#
# Q: What is the difference between local and global scope?
# A: Local variables exist only inside the function.
#    Global variables exist in the module scope.
#    Use the 'global' keyword to modify a global from inside a function.
# =============================================================================
