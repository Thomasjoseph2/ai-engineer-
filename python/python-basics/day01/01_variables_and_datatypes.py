# =============================================================================
# DAY 01 - PART 1: Variables and Data Types
# =============================================================================
# Coming from JavaScript? Here's the key shift in mindset:
#   JS:  let name = "Thomas";   const age = 25;
#   PY:  name = "Thomas"        age = 25
#
# No let/const/var. No semicolons. No type declarations.
# Python figures out the type automatically — this is called DYNAMIC TYPING.
# =============================================================================


# -----------------------------------------------------------------------------
# 1. VARIABLES — Python style
# -----------------------------------------------------------------------------

name = "Thomas"
age = 25
salary = 75000.50
is_employed = True
nothing = None   # None = null in JavaScript

print(name)
print(age)
print(salary)
print(is_employed)
print(nothing)


# -----------------------------------------------------------------------------
# 2. CHECKING TYPES
# -----------------------------------------------------------------------------
# type() tells you the class of any object.
# isinstance() checks if something belongs to a type (use this in real code).

print(type(name))         # <class 'str'>
print(type(age))          # <class 'int'>
print(type(salary))       # <class 'float'>
print(type(is_employed))  # <class 'bool'>
print(type(nothing))      # <class 'NoneType'>

print(isinstance(age, int))    # True
print(isinstance(True, int))   # True  <-- IMPORTANT interview question
# Why? Because bool is a SUBCLASS of int in Python.
# True == 1, False == 0 under the hood.


# -----------------------------------------------------------------------------
# 3. ALL BUILT-IN TYPES — quick overview
# -----------------------------------------------------------------------------

integer_val  = 100          # int
float_val    = 3.14         # float
complex_val  = 2 + 3j       # complex (rarely used but good to know)
string_val   = "hello"      # str
bool_val     = True         # bool
none_val     = None         # NoneType
list_val     = [1, 2, 3]    # list     — mutable, ordered
tuple_val    = (1, 2, 3)    # tuple    — immutable, ordered
set_val      = {1, 2, 3}    # set      — mutable, unordered, unique values
dict_val     = {"a": 1}     # dict     — mutable, key-value pairs


# -----------------------------------------------------------------------------
# 4. DYNAMIC TYPING in action
# -----------------------------------------------------------------------------
# A variable is just a NAME that points to an object.
# You can re-point it to a completely different type anytime.

x = 10
print(type(x))   # int

x = "Now I'm a string"
print(type(x))   # str

# This is fine in Python. Would need 'let' and you still can't change types
# in TypeScript without losing type safety.


# -----------------------------------------------------------------------------
# 5. INTEGERS — no overflow like JavaScript
# -----------------------------------------------------------------------------
# JavaScript has Number.MAX_SAFE_INTEGER (2^53 - 1).
# Python integers can grow as large as your RAM allows.

big_number = 10 ** 100   # 1 followed by 100 zeros — works perfectly
print(big_number)


# -----------------------------------------------------------------------------
# 6. FLOATS — precision issue (same as JavaScript!)
# -----------------------------------------------------------------------------

print(0.1 + 0.2)   # 0.30000000000000004
# This is a binary floating-point limitation, not a Python bug.
# JavaScript has this too: 0.1 + 0.2 === 0.30000000000000004


# -----------------------------------------------------------------------------
# 7. NONE — Python's version of null
# -----------------------------------------------------------------------------
# Always check for None using 'is', not '=='

result = None

if result is None:
    print("No result yet")

# Why 'is None' and not '== None'?
# 'is' checks object identity. None is a singleton — there is only ONE None
# object in Python. So 'is None' is both correct and faster.


# -----------------------------------------------------------------------------
# 8. INTERVIEW QUESTIONS TO REVIEW
# -----------------------------------------------------------------------------
# Q: Is Python dynamically typed?
# A: Yes. Types are associated with objects, not variable names.
#
# Q: Is bool a subclass of int?
# A: Yes. True == 1 and False == 0.
#
# Q: What is None?
# A: The singleton object representing absence of a value. Similar to null in JS.
#
# Q: Can a Python variable change its type?
# A: Yes, because variables are just names pointing to objects.
# =============================================================================
