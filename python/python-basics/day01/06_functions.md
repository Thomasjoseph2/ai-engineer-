# Day 01 — Part 6: Functions (Basics)

> Advanced functions — closures, `*args`, `**kwargs`, decorators — are covered on Day 4. Today: get the foundations solid.

---

## Defining a Function

```python
def greet(name):
    return f"Hello, {name}!"

result = greet("Thomas")
print(result)   # Hello, Thomas!
```

**JavaScript:**
```js
function greet(name) { return `Hello, ${name}!`; }
// or
const greet = (name) => `Hello, ${name}!`;
```

---

## Default Parameters

```python
def greet(name="Guest"):
    return f"Hello, {name}!"

print(greet())          # Hello, Guest!
print(greet("Thomas"))  # Hello, Thomas!
```

> Default values are evaluated **once when the function is defined**, not each time it is called. This matters a lot — see the trap below.

---

## Multiple Return Values

Python can return multiple values as a tuple, and you can unpack them directly:

```python
def calculate(a, b):
    return a + b, a * b    # returns a tuple

addition, multiplication = calculate(10, 5)
print(addition)        # 15
print(multiplication)  # 50
```

If you don't unpack:

```python
result = calculate(10, 5)
print(result)    # (15, 50) — it's a tuple
print(result[0]) # 15
```

---

## Variable Scope

Variables defined inside a function exist only inside it (local scope). Variables defined outside exist in global scope.

```python
x = 10   # global

def show():
    print(x)   # can READ globals

show()   # 10
```

To **modify** a global variable from inside a function, you must declare it with `global`:

```python
count = 0

def increment():
    global count
    count += 1

increment()
increment()
print(count)   # 2
```

> **In real code, avoid `global`.** It makes functions hard to test and reason about. Use return values instead. Understand `global` for interviews.

---

## The Mutable Default Argument Trap ⚠️

This is one of the most common Python interview questions.

**Wrong way:**

```python
def add_item(item, items=[]):
    items.append(item)
    return items

print(add_item(1))   # [1]
print(add_item(2))   # [1, 2]  ← expected [2], got [1, 2]!
print(add_item(3))   # [1, 2, 3]
```

**Why?** The default `[]` is created **once when the function is defined**. Every call that uses the default shares the **same list object**.

**Correct way — use `None`:**

```python
def add_item(item, items=None):
    if items is None:
        items = []          # fresh list created each call
    items.append(item)
    return items

print(add_item(1))   # [1]
print(add_item(2))   # [2]  ← correct now
print(add_item(3))   # [3]
```

> **Rule:** Never use a mutable object (list, dict, set) as a default parameter. Use `None` instead.

---

## Docstrings

Python documents functions with triple-quoted strings right after the `def` line:

```python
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
```

Access it with `.__doc__`:

```python
print(reverse_string.__doc__)
```

---

## Interview Questions for This Section

| Question | Answer |
|----------|--------|
| Can a Python function return multiple values? | Yes — as a tuple, which you can unpack |
| What is the mutable default argument trap? | A mutable default is created once and reused across calls. Use `None` instead. |
| What is local vs global scope? | Local: inside the function. Global: module level. Use `global` keyword to modify globals. |
| Why avoid `global` in real code? | It makes functions dependent on external state — hard to test and reason about |
