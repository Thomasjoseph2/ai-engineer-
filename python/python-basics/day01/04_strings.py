# =============================================================================
# DAY 01 - PART 4: Strings
# =============================================================================
# Strings come up in almost every DSA problem.
# Master indexing, slicing, and the most used methods — you will use these daily.
# =============================================================================


# -----------------------------------------------------------------------------
# 1. CREATING STRINGS
# -----------------------------------------------------------------------------

single = 'hello'
double = "world"
multi  = """This is a
multi-line string"""

print(single)
print(double)
print(multi)

# Strings are IMMUTABLE. You cannot change a character in-place.
name = "Thomas"
# name[0] = "t"   # TypeError: 'str' object does not support item assignment


# -----------------------------------------------------------------------------
# 2. STRING INDEXING
# -----------------------------------------------------------------------------
# Python uses zero-based indexing like JavaScript.
# BONUS: Python also supports negative indexing.

text = "Python"
#        P  y  t  h  o  n
# index: 0  1  2  3  4  5
# neg:  -6 -5 -4 -3 -2 -1

print(text[0])    # P
print(text[1])    # y
print(text[-1])   # n  (last character)
print(text[-2])   # o  (second to last)

# JavaScript: text[text.length - 1] for last character
# Python:     text[-1] — much cleaner


# -----------------------------------------------------------------------------
# 3. STRING SLICING — syntax: string[start:stop:step]
# -----------------------------------------------------------------------------
# start = inclusive, stop = EXCLUSIVE, step = how many to skip

text = "Python Programming"

print(text[0:6])     # Python     (index 0 to 5)
print(text[:6])      # Python     (start defaults to 0)
print(text[7:])      # Programming (stop defaults to end)
print(text[7:18])    # Programming
print(text[::2])     # Pto rgamn  (every 2nd character)
print(text[::-1])    # gnimmargorP nohtyP (reversed)
print(text[0:6:2])   # Pto        (every 2nd char from index 0 to 5)

# Reversing with [::-1] is the Python standard.
# Internally it creates a new string — strings are immutable.


# -----------------------------------------------------------------------------
# 4. IMPORTANT STRING METHODS
# -----------------------------------------------------------------------------

sentence = "  Hello Python World  "

# Case methods:
print(sentence.lower())       # "  hello python world  "
print(sentence.upper())       # "  HELLO PYTHON WORLD  "
print("hello world".capitalize())  # "Hello world"  (first char only)
print("hello world".title())       # "Hello World"  (each word)

# Whitespace removal:
print(sentence.strip())       # "Hello Python World"
print(sentence.lstrip())      # "Hello Python World  "
print(sentence.rstrip())      # "  Hello Python World"

# Searching:
text = "Hello Python World"
print(text.find("Python"))    # 6   (index of first occurrence)
print(text.find("Java"))      # -1  (not found — returns -1, not error)
print(text.count("o"))        # 2   (number of occurrences)
print(text.startswith("Hello"))  # True
print(text.endswith("World"))    # True

# Replacing:
print(text.replace("Python", "JavaScript"))  # Hello JavaScript World
# Note: returns a NEW string — original is unchanged (immutable!)

# Checking character types:
print("123".isdigit())    # True
print("abc".isalpha())    # True
print("abc123".isalnum()) # True
print("  ".isspace())     # True


# -----------------------------------------------------------------------------
# 5. SPLIT AND JOIN — frequently used in DSA
# -----------------------------------------------------------------------------

# split(): string → list
sentence = "I love Python programming"
words = sentence.split()         # splits on whitespace by default
print(words)   # ['I', 'love', 'Python', 'programming']

csv = "apple,banana,cherry"
items = csv.split(",")
print(items)   # ['apple', 'banana', 'cherry']

# join(): list → string
words = ["I", "love", "Python"]
result = " ".join(words)
print(result)   # I love Python

# join is the CORRECT way to build strings from many parts:
parts = ["Hello", " ", "World"]
message = "".join(parts)
print(message)   # Hello World

# WHY NOT USE + IN A LOOP?
# Strings are immutable. Each + creates a new string object.
# In a loop of n iterations, you create O(n) string objects — O(n²) work total.
# join() builds it in O(n).


# -----------------------------------------------------------------------------
# 6. F-STRINGS — the modern way to format strings
# -----------------------------------------------------------------------------

name = "Thomas"
age = 25
score = 98.5678

print(f"My name is {name}")
print(f"I am {age} years old")
print(f"Score: {score:.2f}")     # 98.57 — 2 decimal places
print(f"Age doubled: {age * 2}") # expressions work inside {}

# JavaScript template literals:
# `My name is ${name}`
# Python f-strings are essentially the same idea.


# -----------------------------------------------------------------------------
# 7. STRING IMMUTABILITY IN PRACTICE
# -----------------------------------------------------------------------------

# If you want to "modify" a string, you rebuild it:
word = "hello"

# Replace first character:
new_word = "H" + word[1:]
print(new_word)   # Hello

# A common pattern — convert to list, modify, join back:
chars = list(word)
chars[0] = "H"
result = "".join(chars)
print(result)   # Hello


# -----------------------------------------------------------------------------
# 8. INTERVIEW QUESTIONS TO REVIEW
# -----------------------------------------------------------------------------
# Q: Are strings mutable?
# A: No. Any "modification" creates a new string.
#
# Q: What does text[-1] return?
# A: The last character. Negative indexing starts from the end.
#
# Q: What does text[2:5] return for "Python"?
# A: "tho" — index 2, 3, 4 (stop index is exclusive)
#
# Q: What does text[::-1] do?
# A: Reverses the string.
#
# Q: Why use join() instead of + in a loop?
# A: join() is O(n). Repeated + creates O(n) new objects — O(n²) total.
#
# Q: What does split() return?
# A: A list of substrings.
#
# Q: What does find() return if the substring is not found?
# A: -1
# =============================================================================
