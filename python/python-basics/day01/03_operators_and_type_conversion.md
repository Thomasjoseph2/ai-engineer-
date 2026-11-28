# Day 01 — Part 3: Operators and Type Conversion

> Most operators are identical to JavaScript. Pay close attention to the ones that differ — those are what interviewers ask about.

---

## Arithmetic Operators

```python
a = 17
b = 5

print(a + b)    # 22
print(a - b)    # 12
print(a * b)    # 85
print(a / b)    # 3.4   ← true division, always returns float
print(a // b)   # 3     ← floor division, rounds DOWN
print(a % b)    # 2     ← modulo (remainder)
print(a ** b)   # 1419857  ← exponentiation (17 to the power 5)
```

### `/` vs `//` — Important Difference

| Operator | Name | Example | Result |
|----------|------|---------|--------|
| `/` | True division | `10 / 3` | `3.333...` (float) |
| `//` | Floor division | `10 // 3` | `3` (int) |

**Watch out with negatives:**

```python
print(-7 // 2)   # -4, NOT -3
```

Floor division rounds toward **negative infinity**, not toward zero.  
`-7 / 2 = -3.5` → floor of `-3.5` = `-4`

> JavaScript: `-7 / 2 | 0 = -3` (truncation toward zero — different behavior!)

---

## Comparison Operators

```python
x = 10
y = 20

print(x == y)   # False
print(x != y)   # True
print(x < y)    # True
print(x > y)    # False
print(x <= y)   # True
print(x >= y)   # False
```

### Chained Comparisons — Python Only

```python
age = 25
print(18 <= age <= 60)   # True
```

JavaScript requires: `age >= 18 && age <= 60`  
Python lets you chain them naturally.

---

## Logical Operators

| JavaScript | Python |
|-----------|--------|
| `&&` | `and` |
| `\|\|` | `or` |
| `!` | `not` |

```python
is_logged_in = True
has_permission = False

print(is_logged_in and has_permission)   # False
print(is_logged_in or has_permission)    # True
print(not is_logged_in)                  # False
```

Python short-circuits just like JavaScript — if the first part determines the result, the second part is never evaluated.

---

## Membership Operators — Python's Superpower

JavaScript doesn't have this natively. Python does:

```python
fruits = ["apple", "banana", "cherry"]
print("banana" in fruits)       # True
print("grape" not in fruits)    # True
```

Works on strings:

```python
message = "Hello Python World"
print("Python" in message)      # True
```

Works on dictionaries (checks **keys**):

```python
user = {"name": "Thomas", "age": 25}
print("name" in user)    # True
print("email" in user)   # False
```

---

## Truthy and Falsy Values

Python evaluates values in boolean context. This is similar to JavaScript but with **one key difference**.

**Falsy values in Python:**

```python
False, None, 0, 0.0, "", [], {}, set(), ()
```

Everything else is truthy.

```python
print(bool(0))      # False
print(bool(""))     # False
print(bool([]))     # False
print(bool({}))     # False
print(bool(None))   # False

print(bool(1))      # True
print(bool("hi"))   # True
print(bool([0]))    # True  ← list with one element, even if that element is 0
```

### Python vs JavaScript Difference ⚠️

| Expression | Python | JavaScript |
|------------|--------|------------|
| `bool([])` | `False` | `true` |
| `bool({})` | `False` | `true` |

**Empty collections are FALSY in Python, but TRUTHY in JavaScript.**

Practical use:

```python
items = []
if not items:
    print("List is empty")

items = [1, 2, 3]
if items:
    print("List has items")
```

This is more Pythonic than writing `if len(items) == 0`.

---

## Type Conversion

Python requires **explicit** conversion between types. It won't silently convert like JavaScript sometimes does.

```python
# String → int
age_str = "25"
age_int = int(age_str)
print(age_int + 5)    # 30

# String → float
price = float("99.99")

# Number → string
count_str = str(42)
print("Count: " + count_str)   # Count: 42

# To bool
print(bool(0))        # False
print(bool(1))        # True
print(bool(""))       # False
print(bool("False"))  # True ← TRICKY! Non-empty string is ALWAYS truthy
```

### Common Pitfall

```python
int("25.5")   # ValueError — can't convert decimal string directly to int
```

You need to convert via float first:

```python
result = int(float("25.5"))   # 25
```

### input() Always Returns a String

```python
age = input("Enter your age: ")
print(type(age))   # <class 'str'>

# Always convert when you need a number:
age = int(input("Enter your age: "))
```

---

## Interview Questions for This Section

| Question | Answer |
|----------|--------|
| What is the difference between `/` and `//`? | `/` is true division (float). `//` is floor division (rounded down). |
| What does `-7 // 2` give? | `-4` — floor division rounds toward negative infinity |
| What are falsy values in Python? | `False`, `None`, `0`, `0.0`, `""`, `[]`, `{}`, `set()`, `()` |
| Are empty lists falsy? | Yes in Python. No in JavaScript. |
| What does `in` check on a dictionary? | Keys only, not values |
| What does `bool("False")` return? | `True` — it's a non-empty string |
