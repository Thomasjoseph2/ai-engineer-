# Day 01 — Part 2: Mutability and Object References

> This is one of the most tested concepts in Python interviews. Understand it properly and you'll avoid an entire class of bugs.

---

## The Core Idea

In Python, **variables don't store values — they point to objects**.

When you write `x = 10`, Python creates an integer object `10` in memory and `x` is just a name that points to it.

Whether that object can be changed in-place depends on whether it is **mutable** or **immutable**.

---

## Immutable vs Mutable

| Category | Types |
|----------|-------|
| **Immutable** (cannot change after creation) | `int`, `float`, `str`, `tuple`, `bool`, `NoneType` |
| **Mutable** (can be changed in-place) | `list`, `dict`, `set` |

---

## Immutable in Action

Strings are immutable. When you "modify" a string, Python actually creates a **new string object**:

```python
name = "Thomas"
print(id(name))        # some memory address, e.g. 2345678

name = name + " Joseph"
print(id(name))        # DIFFERENT address — a new object was created
print(name)            # Thomas Joseph
```

The original `"Thomas"` string was never touched. `name` now points to a brand new string.

---

## Mutable in Action

Lists are mutable. The same object gets modified in-place:

```python
numbers = [1, 2, 3]
print(id(numbers))     # e.g. 1234567

numbers.append(4)
print(id(numbers))     # SAME address — same object was modified
print(numbers)         # [1, 2, 3, 4]
```

---

## The Reference Trap ⚠️

This is the most common Python bug for beginners.

When you do `b = a` with a **mutable** object, both variables point to the **same object**. Modifying through `b` also affects `a`.

```python
a = [10, 20, 30]
b = a                  # b is NOT a copy — it's another name for the same list

b.append(40)

print(a)   # [10, 20, 30, 40]  ← a was affected!
print(b)   # [10, 20, 30, 40]

print(a is b)   # True — same object in memory
```

> This is the same in JavaScript:
> ```js
> const a = [10, 20, 30];
> const b = a;
> b.push(40);
> console.log(a);   // [10, 20, 30, 40]
> ```

---

## How to Fix It — Make a Copy

```python
a = [10, 20, 30]
b = a.copy()           # b is a new, separate list

b.append(40)

print(a)   # [10, 20, 30]      ← unaffected
print(b)   # [10, 20, 30, 40]

print(a is b)   # False — different objects
```

Three ways to copy a list:

```python
b = a.copy()   # method 1 — explicit and readable
b = list(a)    # method 2 — using constructor
b = a[:]       # method 3 — full slice
```

---

## Shallow Copy vs Deep Copy

`copy()` only copies the **outer container**. Nested objects are still shared.

```python
nested = [[1, 2], [3, 4]]
shallow = nested.copy()

shallow[0].append(99)

print(nested)   # [[1, 2, 99], [3, 4]]  ← nested was affected!
print(shallow)  # [[1, 2, 99], [3, 4]]
```

**Why?** Both `nested[0]` and `shallow[0]` still point to the same inner list.

For a fully independent copy, use `copy.deepcopy()`:

```python
import copy

nested2 = [[1, 2], [3, 4]]
deep = copy.deepcopy(nested2)

deep[0].append(99)

print(nested2)  # [[1, 2], [3, 4]]     ← unaffected
print(deep)     # [[1, 2, 99], [3, 4]]
```

> We'll cover deep copy fully on Day 6.

---

## `is` vs `==` — Critical Interview Question

| Operator | What it checks |
|----------|---------------|
| `==` | Value equality — do they contain the same data? |
| `is` | Object identity — are they the literally same object in memory? |

```python
a = [1, 2, 3]
b = [1, 2, 3]   # same values, different objects
c = a            # same object

print(a == b)   # True  — same values
print(a is b)   # False — different objects

print(a == c)   # True  — same values
print(a is c)   # True  — same object
```

> **Rule:** Never use `is` to compare values. Only use `is` for:
> - Checking `None`: `if result is None`
> - Checking singleton booleans in special cases

---

## Interview Questions for This Section

| Question | Answer |
|----------|--------|
| What is a mutable object? | An object whose state can change after creation (list, dict, set) |
| What is an immutable object? | An object that cannot change after creation (int, str, tuple) |
| What happens when you do `b = a` with a list? | Both point to the same object — changes through `b` affect `a` |
| How do you copy a list? | `b = a.copy()` for shallow, `copy.deepcopy(a)` for deep |
| What is the difference between `is` and `==`? | `is` checks identity, `==` checks value equality |
| What is a shallow copy? | A new container but nested objects are still shared |
