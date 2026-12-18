# Task 02: Find the Most Frequent Element

# Problem:
# Given a list of integers, find the element that appears most frequently.

# Example:
# numbers = [1, 2, 3, 2, 4, 2, 3, 3, 3]
# Expected output:3

# Because:
# - 1 appears once.
# - 2 appears three times.
# - 3 appears four times.
# - 4 appears once.

# Rules
# 1. Use a Python dictionary.
# 2. Don't use collections.Counter.
# 3. Don't use .count().
# 4. Handle an empty list by returning None.
# 5. If two elements have the same frequency, return either one.

# -----------------------------------------------------------------------

# Test case

# [1, 2, 3, 2, 4, 2, 3, 3, 3]  # 3

# [5, 5, 1, 1, 1, 5]           # 5 or 1

# [7]                          # 7

# []                           # None

# -----------------------------------------------------------------------

numbers = [1, 2, 3, 2, 4, 2, 3, 3, 3]

frequency = {}

for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1

high = 0
number = None
for num, freq in frequency.items():
    if (freq > high):
        high = freq
        number = num

print(number)