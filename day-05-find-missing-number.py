# Task 05: Find the Missing Number

# Problem:
# You're given a list containing n distinct numbers from the range 0 to n.
# One number is missing. Find it.

# Example 1
# numbers = [3, 0, 1]
# Expected output: 2

# Example 2
# numbers = [9, 6, 4, 2, 3, 5, 7, 0, 1]
# Expected output: 8

# Example 3
# numbers = [0] 
# Expected output: 1

# Rules
# 1. Don't use sort() or sorted().
# 2. Don't use external libraries.
# 3. Try solving it in O(n) time.
# 4. Write a function named find_missing().

# ---------------------------------------------------------------------------

def find_missing(numbers):
    n = len(numbers)

    expected_sum = (n*(n + 1))//2
    actual_sum = 0

    for num in numbers:
        actual_sum += num

    return expected_sum - actual_sum

numbers = [3, 0, 1]
print(find_missing(numbers))