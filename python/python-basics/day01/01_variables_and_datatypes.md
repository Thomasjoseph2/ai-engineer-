# Day 01 — Part 1: Variables and Data Types

## How Python is Different from JavaScript

Coming from JavaScript, the first thing you'll notice is how clean Python looks:

**JavaScript**
```js
const name = "Thomas";
let age = 25;
console.log(name);
```

**Python**
```python
name = "Thomas"
age = 25
print(name)
```

No `const`, no `let`, no semicolons, no curly braces. Python uses **indentation** to define code blocks instead.

---

## Variables in Python

Python variables are just **names that point to objects**. You don't declare a type — Python figures it out automatically. This is called **dynamic typing**.

```python
name = "Thomas"
age = 25
salary = 75000.50
is_employed = True
nothing = None
```

You can even reassign a variable to a completely different type:

```python
x = 10
x = "Now I'm a string"   # totally fine in Python
```

> **Interview question:** Is Python dynamically typed?  
> **Answer:** Yes. Types are associated with objects, not variable names.

---

## All Built-in Data Types

| Type | Example | Description |
|------|---------|-------------|
| `int` | `25` | Whole numbers |
| `float` | `3.14` | Decimal numbers |
| `complex` | `2 + 3j` | Complex numbers (rarely used) |
| `str` | `"Thomas"` | Text |
| `bool` | `True` | True or False |
| `NoneType` | `None` | Absence of a value |
| `list` | `[1, 2, 3]` | Ordered, mutable collection |
| `tuple` | `(1, 2, 3)` | Ordered, immutable collection |
| `set` | `{1, 2, 3}` | Unordered, unique values |
| `dict` | `{"name": "Thomas"}` | Key-value pairs |

---

## Checking Types

Use `type()` to see what type something is:

```python
name = "Thomas"
print(type(name))   # <class 'str'>
print(type(25))     # <class 'int'>
```

Use `isinstance()` when you need to check in real code:

```python
age = 25
print(isinstance(age, int))    # True
print(isinstance(True, int))   # True  ← important!
```

> **Why does `isinstance(True, int)` return `True`?**  
> Because `bool` is a **subclass of `int`** in Python. `True == 1` and `False == 0` under the hood. This is a common interview question.

---

## int — No Overflow

JavaScript's `Number` has a max safe integer (`2^53 - 1`). Python integers can grow as large as your RAM allows:

```python
big_number = 10 ** 100   # works perfectly
print(big_number)
```

---

## float — Precision Issue

```python
print(0.1 + 0.2)   # 0.30000000000000004
```

This is **not a Python bug**. It's a binary floating-point limitation. JavaScript has this exact same issue.

---

## None — Python's null

JavaScript uses `null`. Python uses `None`.

```python
result = None

if result is None:
    print("No result yet")
```

> **Why `is None` and not `== None`?**  
> `None` is a **singleton** — there is only one `None` object in all of Python. `is` checks identity, so `is None` is both correct and more Pythonic.

---

## Interview Questions for This Section

| Question | Answer |
|----------|--------|
| Is Python dynamically typed? | Yes — types belong to objects, not variables |
| Is `bool` a subclass of `int`? | Yes — `True == 1`, `False == 0` |
| What is `None`? | The singleton representing absence of a value |
| Can a variable change its type? | Yes — variables are just names pointing to objects |
| What is `type()` used for? | To inspect the type of any object |
