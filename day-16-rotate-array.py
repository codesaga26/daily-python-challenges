# Task 16: Rotate Array by K Positions

# Given an array, rotate it to the right by K positions.

# Example:
# numbers = [1, 2, 3, 4, 5]
# k = 2

# Expected output:
# [4, 5, 1, 2, 3]

# Another example:
# numbers = [1, 2, 3, 4, 5]
# k = 1

# # Expected output:
# [5, 1, 2, 3, 4]

# Rules:
# - Don't use external libraries.
# - Try to solve it using slicing or loops.
# - Handle cases where k is greater than the array length.

def rotate_array(numbers, k):

    if not numbers:
        return []

    k = k % len(numbers)

    first_part = numbers[:-k]
    last_part = numbers[-k:]

    numbers = last_part + first_part

    return numbers

numbers = [1, 2, 3, 4, 5]
k = 9

print(rotate_array(numbers, k))
# Expected: [4, 5, 1, 2, 3]