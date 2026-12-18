# Task 01: Find the Second Largest Number

# Objective: Practice arrays (Python lists), loops, conditional logic and problem-solving.
# The problem

# Write a Python program that finds the second-largest distinct number in a list without using sort(), sorted(), or max().

# Example 1:
# numbers = [10, 5, 20, 8, 20, 15]

# # Expected output:
# 15

# Example 2:
# numbers = [4, 4, 4, 2, 2]

# Expected output:
# 2

# Example 3:
# numbers = [10, 10, 10]

# Expected output:
# None

# ---------------------------------------------------------------------------------------------------

# your rules
# 1. Don't use sort() or sorted().
# 2. Don't use max() or min().
# 3. Try solving using a single loop.
# 4. Handle duplicate numbers.
# 5. Handle lists without a second distinct largest number.

# Write the code with the example and get the expected output

# ----------------------------------------------------------------------------------------------------

numbers = [10, 10, 10]

largest = numbers[0]
second_largest = float('-inf')

for num in numbers[1:]:
    if num > largest:
        second_largest = largest
        largest = num

    elif num < largest and num > second_largest:
        second_largest = num

    
if second_largest==float('-inf'):
    second_largest = None

print("Second Largest: ", second_largest)