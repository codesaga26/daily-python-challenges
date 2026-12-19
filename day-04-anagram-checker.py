# Task 04: Check for Anagrams

# Problem: Write a Python function that checks whether two strings are anagrams.

# Two strings are anagrams if they contain exactly the same characters with the same frequencies, but possibly in a different order.

# Example:
# str1 = "listen"
# str2 = "silent"
# Expected: True

# Another example:
# str1 = "hello"
# str2 = "world"
# Expected: False


# Rules
# 1. Don't use sorted().
# 2. Don't use external libraries.
# 3. Ignore spaces and uppercase/lowercase differences.
# 4. Create a function called is_anagram().

# Test cases

# is_anagram("listen", "silent")        # True
# is_anagram("hello", "world")          # False
# is_anagram("Dormitory", "Dirty room") # True
# is_anagram("aabb", "abab")            # True

# --------------------------------------------------------------------------------

def is_anagram(str1, str2):
    str1 = str1.lower()
    str2 = str2.lower()

    freq1 = {}
    freq2 = {}

    for char in str1:
        if char.strip() == "":
            continue
        freq1[char] = freq1.get(char, 0) + 1

    for char in str2:
        if char.strip() == "":
            continue
        freq2[char] = freq2.get(char, 0) + 1

    return freq1 == freq2

print(is_anagram("Dormitory", "Dirty room"))