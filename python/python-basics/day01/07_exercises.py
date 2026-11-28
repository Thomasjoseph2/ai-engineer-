# =============================================================================
# DAY 01 - EXERCISES: Solve These Yourself First!
# =============================================================================
# INSTRUCTIONS:
#   1. Read the problem carefully.
#   2. Try to solve it WITHOUT looking at the solution (minimum 10–15 minutes).
#   3. Only look at the solution after you've tried or are truly stuck.
#   4. After reading the solution, re-implement it yourself from scratch.
#
# This is how you build muscle memory. Reading code ≠ writing code.
# =============================================================================


# =============================================================================
# PROBLEM 1: Reverse a String (WITHOUT using [::-1])
# =============================================================================
# Input:  "hello"
# Output: "olleh"
#
# Constraint: Do not use text[::-1] or reversed() or any built-in reverse.
# Think: Can you traverse from the end to the start manually?

def reverse_string(text):
    # ----- YOUR CODE HERE -----
    pass


# ----- SOLUTION (don't peek until you've tried!) -----
def reverse_string_solution(text):
    result = ""
    for i in range(len(text) - 1, -1, -1):
        result += text[i]
    return result

# EXPLANATION:
# range(len(text) - 1, -1, -1) generates indices from last to first.
# For "hello" (length 5): 4, 3, 2, 1, 0
# We build the result string character by character.
#
# Time:  O(n) — visit each character once
# Space: O(n) — building a new string of same length
#
# Note: In production Python, text[::-1] is preferred. This version
# is asked in interviews to test loop control.

print("Problem 1:", reverse_string_solution("hello"))   # olleh
print("Problem 1:", reverse_string_solution("Python"))  # nohtyP


# =============================================================================
# PROBLEM 2: Check Palindrome (Without [::-1])
# =============================================================================
# A palindrome reads the same forwards and backwards.
# Input:  "madam"  → True
# Input:  "hello"  → False
# Input:  "racecar" → True
#
# Think: compare characters from both ends moving toward the middle.

def is_palindrome(text):
    # ----- YOUR CODE HERE -----
    pass


# ----- SOLUTION -----
def is_palindrome_solution(text):
    left = 0
    right = len(text) - 1

    while left < right:
        if text[left] != text[right]:
            return False
        left += 1
        right -= 1

    return True

# EXPLANATION:
# Two-pointer technique — start one pointer at each end.
# Compare characters. If mismatch → not palindrome.
# Move both pointers inward. If they meet → palindrome.
#
# Time:  O(n) — at most n/2 comparisons
# Space: O(1) — only two pointer variables
#
# This is BETTER than reversing the string because:
# - We stop early on first mismatch (no need to reverse everything)
# - O(1) space instead of O(n)

print("Problem 2:", is_palindrome_solution("madam"))    # True
print("Problem 2:", is_palindrome_solution("racecar"))  # True
print("Problem 2:", is_palindrome_solution("hello"))    # False


# =============================================================================
# PROBLEM 3: Second Largest Distinct Number
# =============================================================================
# Input:  [10, 5, 20, 8, 20, 15]
# Output: 15
#
# Input:  [10, 10, 10]
# Output: None (no second distinct number)
#
# Input:  [5]
# Output: None (only one element)
#
# IMPORTANT: You want the second DISTINCT value.
# [20, 20, 15] → largest is 20, second largest DISTINCT is 15 (not 20 again).

def second_largest(numbers):
    # ----- YOUR CODE HERE -----
    pass


# ----- SOLUTION -----
def second_largest_solution(numbers):
    unique = list(set(numbers))   # remove duplicates
    if len(unique) < 2:
        return None
    unique.sort()
    return unique[-2]             # second from last after sorting

# EXPLANATION:
# 1. Convert to set → removes duplicates.
# 2. Convert back to list so we can sort.
# 3. Sort ascending → second largest is at index -2.
# 4. If fewer than 2 distinct values, return None.
#
# Time:  O(n log n) — dominated by sort
# Space: O(n) — for the set/list

print("Problem 3:", second_largest_solution([10, 5, 20, 8, 20, 15]))  # 15
print("Problem 3:", second_largest_solution([10, 10, 10]))             # None
print("Problem 3:", second_largest_solution([5]))                      # None

# FOLLOW-UP QUESTION an interviewer might ask:
# Can you do this in O(n) time?
# YES! Track first_max and second_max in a single pass.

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

print("Problem 3 O(n):", second_largest_linear([10, 5, 20, 8, 20, 15]))  # 15


# =============================================================================
# PROBLEM 4: Character Frequency
# =============================================================================
# Input:  "programming"
# Output: {'p':1, 'r':2, 'o':1, 'g':2, 'a':1, 'm':2, 'i':1, 'n':1}
#
# Constraint: Use a dictionary manually. Don't use collections.Counter.

def char_frequency(text):
    # ----- YOUR CODE HERE -----
    pass


# ----- SOLUTION -----
def char_frequency_solution(text):
    frequency = {}

    for char in text:
        if char in frequency:
            frequency[char] += 1
        else:
            frequency[char] = 1

    return frequency

# ALTERNATIVE — using dict.get() (more Pythonic):
def char_frequency_v2(text):
    frequency = {}
    for char in text:
        frequency[char] = frequency.get(char, 0) + 1
    return frequency

# EXPLANATION:
# get(key, default) returns the value if key exists, else returns the default.
# frequency.get(char, 0) → 0 if char not seen yet.
# Then we add 1.
#
# Time:  O(n) — single pass through string
# Space: O(k) — k is number of unique characters (at most 26 for lowercase)

print("Problem 4:", char_frequency_solution("programming"))
print("Problem 4:", char_frequency_v2("programming"))


# =============================================================================
# PROBLEM 5: First Non-Repeating Character
# =============================================================================
# Input:  "aabbcde"
# Output: "c"
#
# Input:  "aabb"
# Output: None (all characters repeat)
#
# APPROACH: Two-pass algorithm
# Pass 1: Count frequency of each character.
# Pass 2: Find first character with frequency 1.
# Why two passes? We need the FIRST (position matters) and NON-REPEATING (count matters).

def first_non_repeating(text):
    # ----- YOUR CODE HERE -----
    pass


# ----- SOLUTION -----
def first_non_repeating_solution(text):
    # Pass 1: build frequency map
    frequency = {}
    for char in text:
        frequency[char] = frequency.get(char, 0) + 1

    # Pass 2: find first with count == 1
    for char in text:
        if frequency[char] == 1:
            return char

    return None   # all characters repeat

# EXPLANATION:
# We can't just find any non-repeating character — we need the FIRST one.
# So we must traverse the string in ORDER (second pass) while having
# the frequency information from the first pass.
#
# Time:  O(n) — two passes, each O(n)
# Space: O(k) — frequency map with k unique characters

print("Problem 5:", first_non_repeating_solution("aabbcde"))  # c
print("Problem 5:", first_non_repeating_solution("aabb"))     # None
print("Problem 5:", first_non_repeating_solution("abcabc"))   # None
print("Problem 5:", first_non_repeating_solution("abcd"))     # a


# =============================================================================
# SELF-ASSESSMENT AFTER SOLVING
# =============================================================================
# For each problem you solved, ask yourself:
#
# 1. Did I get the correct output?
# 2. What is the time complexity?
# 3. What is the space complexity?
# 4. What edge cases should I test?
#    - Empty string ""
#    - Single character "a"
#    - All same characters "aaaa"
#    - Mixed case "Hello" (is "H" == "h"?)
# 5. Is there a more Pythonic way to write this?
# =============================================================================
