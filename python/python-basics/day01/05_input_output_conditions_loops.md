# Day 01 — Part 5: Input, Output, Conditions, and Loops

---

## Output — print()

```python
print("Hello World")

# Multiple values — separated by space by default
print("Name:", "Thomas", "Age:", 25)   # Name: Thomas Age: 25

# Custom separator
print("2024", "11", "28", sep="-")     # 2024-11-28

# No newline at end
print("Loading", end="")
print("...")   # Loading...

# F-string
name = "Thomas"
age = 25
print(f"Name: {name}, Age: {age}")
```

---

## Input — Always Returns a String

```python
name = input("Enter your name: ")
age  = int(input("Enter your age: "))     # must convert!
price = float(input("Enter price: "))     # must convert!
```

> **Common bug:** Forgetting to convert the input.
> ```python
> age = input("Age: ")
> print(age + 5)   # TypeError — can't add str and int
> ```

---

## Conditional Statements

Python uses `if / elif / else`. No parentheses needed. Colon (`:`) ends the condition. Body is indented.

```python
age = 20

if age >= 18:
    print("Adult")
elif age >= 13:
    print("Teenager")
else:
    print("Child")
```

**JavaScript:**
```js
if (age >= 18) {
    console.log("Adult");
} else if (age >= 13) {
    console.log("Teenager");
} else {
    console.log("Child");
}
```

### Chained Comparisons

```python
score = 75
if 60 <= score <= 90:
    print("Pass with average marks")
```

### Ternary / One-Line if

**JavaScript:** `const label = age >= 18 ? "Adult" : "Minor";`  
**Python:**
```python
label = "Adult" if age >= 18 else "Minor"
```

---

## For Loop with range()

```
range(stop)              → 0, 1, 2, ..., stop-1
range(start, stop)       → start, ..., stop-1
range(start, stop, step) → start, start+step, ...
```

```python
for i in range(5):
    print(i)   # 0 1 2 3 4

for i in range(1, 6):
    print(i)   # 1 2 3 4 5

for i in range(0, 10, 2):
    print(i)   # 0 2 4 6 8

# Count down:
for i in range(5, 0, -1):
    print(i)   # 5 4 3 2 1
```

---

## Looping Over a Collection

```python
fruits = ["apple", "banana", "cherry"]

for fruit in fruits:
    print(fruit)
```

---

## enumerate() — Loop with Index

**JavaScript:** `fruits.forEach((fruit, index) => ...)`  
**Python:**

```python
fruits = ["apple", "banana", "cherry"]

for index, fruit in enumerate(fruits):
    print(index, fruit)
# 0 apple
# 1 banana
# 2 cherry

# Start index at 1:
for index, fruit in enumerate(fruits, start=1):
    print(index, fruit)
# 1 apple
# 2 banana
# 3 cherry
```

---

## zip() — Loop Over Two Lists Together

```python
names = ["Thomas", "John", "Alex"]
ages  = [25, 26, 27]

for name, age in zip(names, ages):
    print(f"{name} is {age} years old")
```

> `zip()` stops at the **shorter** list:
> ```python
> a = [1, 2, 3]
> b = [10, 20]
> for x, y in zip(a, b):
>     print(x, y)   # (1, 10)  (2, 20)  — 3 is never reached
> ```

---

## While Loop

```python
count = 1
while count <= 5:
    print(count)
    count += 1
```

> Python has no `++` operator. Use `count += 1`.

---

## break and continue

**break** — exit the loop immediately:

```python
for i in range(10):
    if i == 5:
        break
    print(i)   # 0 1 2 3 4
```

**continue** — skip current iteration, move to next:

```python
for i in range(5):
    if i == 2:
        continue
    print(i)   # 0 1 3 4
```

---

## for-else — Python-only Feature

The `else` block runs **only if the loop finished without hitting a `break`**:

```python
target = 7
for i in range(5):
    if i == target:
        print("Found!")
        break
else:
    print("Not found")   # This runs — 7 is not in range(5)
```

This is useful for search patterns. If you find what you're looking for and `break`, the `else` doesn't run.

---

## Interview Questions for This Section

| Question | Answer |
|----------|--------|
| What does `range(1, 5)` produce? | `1, 2, 3, 4` — stop is exclusive |
| What does `enumerate()` do? | Yields `(index, value)` pairs while looping |
| What does `zip()` do? | Pairs elements from two iterables. Stops at the shorter one. |
| What is the difference between `break` and `continue`? | `break` exits the loop. `continue` skips to the next iteration. |
| What is `for-else`? | The `else` runs only if the loop completed without a `break` |
