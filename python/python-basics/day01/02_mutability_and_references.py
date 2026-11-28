# =============================================================================
# DAY 01 - PART 2: Mutability and Object References
# =============================================================================
# This is one of the most important concepts in Python interviews.
# If you understand this well, you'll avoid a whole class of bugs.
#
# KEY IDEA:
#   In Python, variables don't store values — they POINT to objects.
#   Multiple variables can point to the SAME object.
#   Whether the object can be changed in-place depends on MUTABILITY.
# =============================================================================


# -----------------------------------------------------------------------------
# 1. IMMUTABLE OBJECTS — cannot be changed after creation
# -----------------------------------------------------------------------------
# Immutable types: int, float, str, tuple, bool, NoneType
#
# When you "modify" an immutable object, Python creates a NEW object.

name = "Thomas"
print(id(name))   # id() gives you the memory address of the object

name = name + " Joseph"
print(id(name))   # DIFFERENT address — a new string was created
print(name)       # Thomas Joseph

# The original "Thomas" string was not modified.
# A new string "Thomas Joseph" was created and 'name' now points to it.

# Same with integers:
x = 10
print(id(x))

x = x + 1
print(id(x))   # Different id — new int object was created


# -----------------------------------------------------------------------------
# 2. MUTABLE OBJECTS — can be changed in-place
# -----------------------------------------------------------------------------
# Mutable types: list, dict, set

numbers = [1, 2, 3]
print(id(numbers))

numbers.append(4)
print(id(numbers))   # SAME address — the list was modified in-place
print(numbers)       # [1, 2, 3, 4]


# -----------------------------------------------------------------------------
# 3. THE REFERENCE TRAP — most common Python bug for beginners
# -----------------------------------------------------------------------------
# When you do b = a with a mutable object, BOTH point to the same object.
# Modifying through b also affects a.

a = [10, 20, 30]
b = a             # b is NOT a copy — it's another name for the same list

b.append(40)

print(a)   # [10, 20, 30, 40]  <-- a was affected!
print(b)   # [10, 20, 30, 40]

print(a is b)   # True — same object in memory

# JavaScript equivalent:
#   const a = [10, 20, 30];
#   const b = a;
#   b.push(40);
#   console.log(a);  // [10, 20, 30, 40]
# Same behavior! Reference semantics for objects.


# -----------------------------------------------------------------------------
# 4. HOW TO FIX IT — make a copy
# -----------------------------------------------------------------------------

a = [10, 20, 30]
b = a.copy()      # b is a SHALLOW COPY — a new list object

b.append(40)

print(a)   # [10, 20, 30]      — a is unaffected
print(b)   # [10, 20, 30, 40]

print(a is b)   # False — different objects
print(a == b)   # False — different values now

# Alternative ways to copy a list:
c = list(a)      # Using list() constructor
d = a[:]         # Using full slice


# -----------------------------------------------------------------------------
# 5. SHALLOW vs DEEP COPY — the nuance
# -----------------------------------------------------------------------------
# Shallow copy creates a new container but DOESN'T copy nested objects.
# Deep copy copies everything recursively.

nested = [[1, 2], [3, 4]]
shallow = nested.copy()

shallow[0].append(99)   # Modifying the inner list

print(nested)   # [[1, 2, 99], [3, 4]]  <-- nested was affected!
print(shallow)  # [[1, 2, 99], [3, 4]]

# Why? Because shallow copy only copied the outer list.
# Both nested[0] and shallow[0] still point to the SAME inner list.

# For deep copy, use the copy module:
import copy

nested2 = [[1, 2], [3, 4]]
deep = copy.deepcopy(nested2)

deep[0].append(99)

print(nested2)  # [[1, 2], [3, 4]]  — unaffected
print(deep)     # [[1, 2, 99], [3, 4]]

# We'll revisit deep copy in detail on Day 6.


# -----------------------------------------------------------------------------
# 6. is vs == — a critical interview question
# -----------------------------------------------------------------------------
# ==  checks VALUE equality (do they contain the same data?)
# is  checks IDENTITY (are they the literally same object in memory?)

a = [1, 2, 3]
b = [1, 2, 3]   # same values, different objects
c = a            # same object

print(a == b)   # True  — same values
print(a is b)   # False — different objects

print(a == c)   # True  — same values
print(a is c)   # True  — same object

# For small integers and short strings, Python may intern (reuse) objects:
x = 256
y = 256
print(x is y)   # True  — Python caches small integers (-5 to 256)

x = 1000
y = 1000
print(x is y)   # May be False — not cached (implementation detail)

# RULE: Never use 'is' to compare values. Use 'is' only for:
#   - Checking against None:   if result is None
#   - Checking against True/False in special cases


# -----------------------------------------------------------------------------
# 7. IMMUTABLE doesn't mean the variable can't change
# -----------------------------------------------------------------------------
# IMMUTABLE = the OBJECT itself cannot change
# The VARIABLE (name/reference) can always be reassigned to a new object

x = 5      # x points to int object 5
x = 10     # x now points to int object 10
# The integer 5 didn't change — x just points elsewhere now.

# Compare with mutable:
lst = [1, 2, 3]
lst.append(4)   # The same list object was changed in-place


# -----------------------------------------------------------------------------
# 8. INTERVIEW QUESTIONS TO REVIEW
# -----------------------------------------------------------------------------
# Q: What is a mutable object?
# A: An object whose internal state can be changed after creation.
#    Examples: list, dict, set.
#
# Q: What is an immutable object?
# A: An object whose internal state cannot be changed after creation.
#    Examples: int, float, str, tuple.
#
# Q: What is the difference between is and ==?
# A: == checks value equality. is checks object identity (same memory address).
#
# Q: What happens when you do b = a with a list?
# A: Both a and b reference the SAME list. Modifying through b also affects a.
#
# Q: How do you make a copy of a list?
# A: b = a.copy() or b = list(a) or b = a[:]  for a shallow copy.
#    Use copy.deepcopy(a) for a deep copy.
# =============================================================================
