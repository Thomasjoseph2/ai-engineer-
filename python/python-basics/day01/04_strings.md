# Day 01 — Part 4: Strings

> Strings appear in almost every DSA problem. Master indexing, slicing, and the common methods — you will use these every single day.

---

## Creating Strings

```python
single = 'hello'
double = "world"
multi  = """This is a
multi-line string"""
```

Strings are **immutable**. You cannot change a character in-place:

```python
name = "Thomas"
name[0] = "t"   # TypeError — not allowed
```

---

## String Indexing

Python uses zero-based indexing like JavaScript, plus **negative indexing** starting from the end.

```python
text = "Python"
#       P  y  t  h  o  n
# +ve:  0  1  2  3  4  5
# -ve: -6 -5 -4 -3 -2 -1

print(text[0])    # P
print(text[1])    # y
print(text[-1])   # n  ← last character
print(text[-2])   # o  ← second to last
```

JavaScript: `text[text.length - 1]` for last character  
Python: `text[-1]` — much cleaner

---

## String Slicing

**Syntax:** `string[start : stop : step]`

- `start` — index to begin at (inclusive)
- `stop` — index to stop at (**exclusive** — this index is NOT included)
- `step` — how many characters to skip

```python
text = "Python Programming"

print(text[0:6])     # Python       (index 0 to 5)
print(text[:6])      # Python       (start defaults to 0)
print(text[7:])      # Programming  (stop defaults to end)
print(text[::2])     # Pto rgamn    (every 2nd character)
print(text[::-1])    # gnimmargorP nohtyP  (reversed!)
print(text[0:6:2])   # Pto          (every 2nd char, positions 0–5)
```

> **`text[::-1]` is the standard Python way to reverse a string.**

---

## Important String Methods

| Method | What it does | Example |
|--------|-------------|---------|
| `lower()` | Lowercase | `"HELLO".lower()` → `"hello"` |
| `upper()` | Uppercase | `"hello".upper()` → `"HELLO"` |
| `capitalize()` | First char only | `"hello world".capitalize()` → `"Hello world"` |
| `title()` | Each word | `"hello world".title()` → `"Hello World"` |
| `strip()` | Remove surrounding whitespace | `"  hi  ".strip()` → `"hi"` |
| `lstrip()` | Remove left whitespace | `"  hi  ".lstrip()` → `"hi  "` |
| `rstrip()` | Remove right whitespace | `"  hi  ".rstrip()` → `"  hi"` |
| `find()` | Index of first match | `"hello".find("l")` → `2` |
| `count()` | Count occurrences | `"hello".count("l")` → `2` |
| `replace()` | Replace substring | `"hello".replace("l", "r")` → `"herro"` |
| `startswith()` | Check prefix | `"hello".startswith("he")` → `True` |
| `endswith()` | Check suffix | `"hello".endswith("lo")` → `True` |
| `isdigit()` | All digits? | `"123".isdigit()` → `True` |
| `isalpha()` | All letters? | `"abc".isalpha()` → `True` |
| `isalnum()` | All letters/digits? | `"abc123".isalnum()` → `True` |

### find() returns -1 if not found (no error):

```python
text = "Hello Python"
print(text.find("Java"))   # -1
```

---

## split() and join()

These two are used constantly in DSA problems.

### split() — string to list

```python
sentence = "I love Python programming"
words = sentence.split()          # splits on whitespace
print(words)   # ['I', 'love', 'Python', 'programming']

csv = "apple,banana,cherry"
items = csv.split(",")
print(items)   # ['apple', 'banana', 'cherry']
```

### join() — list to string

```python
words = ["I", "love", "Python"]
result = " ".join(words)
print(result)   # I love Python

# Join with no separator:
chars = ["P", "y", "t", "h", "o", "n"]
word = "".join(chars)
print(word)   # Python
```

### Why use join() instead of `+` in a loop?

```python
# BAD — creates O(n) new string objects
result = ""
for word in words:
    result += word   # each + creates a new string

# GOOD — O(n) total work
result = "".join(words)
```

Strings are immutable. Every `+` creates a **new string object**. In a loop of 1000 iterations, you're creating 1000 strings. `join()` does it in one pass.

---

## F-Strings — Modern String Formatting

```python
name = "Thomas"
age = 25
score = 98.5678

print(f"My name is {name}")
print(f"I am {age} years old")
print(f"Score: {score:.2f}")      # 98.57 — 2 decimal places
print(f"Age doubled: {age * 2}")  # expressions work inside {}
```

JavaScript equivalent: `` `My name is ${name}` ``  
Python f-strings work the same way.

---

## Rebuilding a String (since it's immutable)

If you need to "modify" a string, the common pattern is:

```python
word = "hello"

# Option 1: slice and concatenate
new_word = "H" + word[1:]
print(new_word)   # Hello

# Option 2: convert to list, modify, join back
chars = list(word)
chars[0] = "H"
result = "".join(chars)
print(result)     # Hello
```

---

## Interview Questions for This Section

| Question | Answer |
|----------|--------|
| Are strings mutable? | No — any "modification" creates a new string |
| What does `text[-1]` return? | The last character |
| What does `text[2:5]` return for `"Python"`? | `"tho"` — indices 2, 3, 4 (stop is exclusive) |
| What does `text[::-1]` do? | Reverses the string |
| Why use `join()` instead of `+` in a loop? | `join()` is O(n). Repeated `+` is O(n²). |
| What does `find()` return if not found? | `-1` |
| What does `split()` return? | A list of substrings |
