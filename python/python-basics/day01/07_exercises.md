# Day 01 — Part 7: Coding Exercises

> **How to use this file:**
> 1. Read the problem statement.
> 2. Close this file and try to solve it yourself — minimum 10–15 minutes.
> 3. Only come back to look at the solution after you've genuinely tried.
> 4. After reading the solution, re-implement it from scratch without looking.
>
> Reading code ≠ writing code. The re-implementation step is what builds muscle memory.

---

## Problem 1: Reverse a String

**Input:** `"hello"`  
**Output:** `"olleh"`

**Constraint:** Do not use `[::-1]` or `reversed()`. Traverse manually.

---

### Solution

```python
def reverse_string(text):
    result = ""
    for i in range(len(text) - 1, -1, -1):
        result += text[i]
    return result

print(reverse_string("hello"))   # olleh
print(reverse_string("Python"))  # nohtyP
```

**Explanation:**  
`range(len(text) - 1, -1, -1)` generates indices from the last position down to `0`.  
For `"hello"` (length 5): indices `4, 3, 2, 1, 0` → picks `o, l, l, e, h`.

| Complexity | Value |
|-----------|-------|
| Time | O(n) — visit each character once |
| Space | O(n) — building a new string of same length |

**Follow-up an interviewer might ask:**  
"Why not just use `[::-1]`?"  
Answer: In production, `[::-1]` is preferred. This version tests your understanding of loop control and index traversal.

---

## Problem 2: Check Palindrome

A palindrome reads the same forwards and backwards.

**Input:** `"madam"` → `True`  
**Input:** `"racecar"` → `True`  
**Input:** `"hello"` → `False`

**Constraint:** Do not use slicing to reverse and compare. Use two pointers.

---

### Solution

```python
def is_palindrome(text):
    left = 0
    right = len(text) - 1

    while left < right:
        if text[left] != text[right]:
            return False
        left += 1
        right -= 1

    return True

print(is_palindrome("madam"))    # True
print(is_palindrome("racecar"))  # True
print(is_palindrome("hello"))    # False
```

**Explanation:**  
Two pointers start at opposite ends. Compare characters. If any mismatch → not a palindrome. Move both inward. If they cross → it's a palindrome.

| Complexity | Value |
|-----------|-------|
| Time | O(n) — at most n/2 comparisons |
| Space | O(1) — only two pointer variables |

**Why this is better than reversing:**
- Stops early on the first mismatch
- O(1) space instead of O(n)

---

## Problem 3: Second Largest Distinct Number

**Input:** `[10, 5, 20, 8, 20, 15]` → `15`  
**Input:** `[10, 10, 10]` → `None` (no second distinct value)  
**Input:** `[5]` → `None`

**Important:** You want the second **distinct** value, not just the second element after sorting.

---

### Solution — O(n log n)

```python
def second_largest(numbers):
    unique = list(set(numbers))   # remove duplicates
    if len(unique) < 2:
        return None
    unique.sort()
    return unique[-2]             # second from last

print(second_largest([10, 5, 20, 8, 20, 15]))  # 15
print(second_largest([10, 10, 10]))             # None
```

**Explanation:**  
Convert to set → removes duplicates. Sort → second largest is at index `-2`.

| Complexity | Value |
|-----------|-------|
| Time | O(n log n) — dominated by sort |
| Space | O(n) — for the set/list |

---

### Follow-up: Can you do O(n)?

Yes — track `first_max` and `second_max` in a single pass:

```python
def second_largest_linear(numbers):
    if len(numbers) < 2:
        return None

    first = second = float('-inf')   # negative infinity

    for num in numbers:
        if num > first:
            second = first
            first = num
        elif num > second and num != first:
            second = num

    return second if second != float('-inf') else None

print(second_largest_linear([10, 5, 20, 8, 20, 15]))  # 15
```

| Complexity | Value |
|-----------|-------|
| Time | O(n) — single pass |
| Space | O(1) — just two variables |

---

## Problem 4: Character Frequency

**Input:** `"programming"`  
**Output:** `{'p':1, 'r':2, 'o':1, 'g':2, 'a':1, 'm':2, 'i':1, 'n':1}`

**Constraint:** Use a dictionary manually. Do not use `collections.Counter`.

---

### Solution

```python
def char_frequency(text):
    frequency = {}
    for char in text:
        frequency[char] = frequency.get(char, 0) + 1
    return frequency

print(char_frequency("programming"))
```

**Explanation:**  
`dict.get(key, default)` returns the value if the key exists, otherwise returns the default.  
`frequency.get(char, 0)` → `0` if the character hasn't been seen yet. Then add `1`.

| Complexity | Value |
|-----------|-------|
| Time | O(n) — single pass through the string |
| Space | O(k) — k is the number of unique characters (at most 26 for lowercase) |

---

## Problem 5: First Non-Repeating Character

**Input:** `"aabbcde"` → `"c"`  
**Input:** `"aabb"` → `None` (all characters repeat)

**Approach:** Two-pass algorithm

- **Pass 1:** Count the frequency of every character.
- **Pass 2:** Find the first character with frequency `1`.

Why two passes? We need **first** (position matters) AND **non-repeating** (count matters). We can't determine both in one pass.

---

### Solution

```python
def first_non_repeating(text):
    # Pass 1: build frequency map
    frequency = {}
    for char in text:
        frequency[char] = frequency.get(char, 0) + 1

    # Pass 2: find first with count == 1
    for char in text:
        if frequency[char] == 1:
            return char

    return None   # all characters repeat

print(first_non_repeating("aabbcde"))  # c
print(first_non_repeating("aabb"))     # None
print(first_non_repeating("abcd"))     # a
```

**Explanation:**  
We traverse the string in its original order (second pass) while using the frequency data from the first pass. This guarantees we return the character that appears **earliest** in the string.

| Complexity | Value |
|-----------|-------|
| Time | O(n) — two passes, each O(n) |
| Space | O(k) — frequency map |

---

## Self-Assessment After Solving

For each problem, ask yourself:

1. Did I get the correct output on all test cases?
2. What is the time complexity?
3. What is the space complexity?
4. What edge cases should I handle?
   - Empty string `""`
   - Single character `"a"`
   - All same characters `"aaaa"`
   - Mixed case `"Hello"` — is `"H"` == `"h"`?
5. Is there a more Pythonic or efficient way?

---

## Quick Interview Complexity Reference

| Problem | Time | Space |
|---------|------|-------|
| Reverse string (manual) | O(n) | O(n) |
| Palindrome (two pointer) | O(n) | O(1) |
| Second largest (sort) | O(n log n) | O(n) |
| Second largest (linear) | O(n) | O(1) |
| Character frequency | O(n) | O(k) |
| First non-repeating | O(n) | O(k) |
