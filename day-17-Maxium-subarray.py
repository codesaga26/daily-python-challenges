# Task 17: Maximum Subarray Sum (Kadane's Algorithm)

# The problem:

# Given an integer array (which may contain negative numbers), find the maximum sum of a contiguous subarray.

# Example:
# numbers = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

# # Expected output: 6

# Why 6?

# The best subarray is:
# [4, -1, 2, 1]

# 4 + (-1) + 2 + 1 = 6


# Rules
# - The subarray must contain consecutive elements.
# - Don't use nested loops.
# - Aim for O(n) time complexity.
# - Implement max_subarray_sum(numbers).

def max_subarray_sum(numbers):
    current_sum = numbers[0]
    maximum_sum = numbers[0]

    for num in numbers[1:]:
        current_sum = max(num, current_sum + num)
        maximum_sum = max(maximum_sum, current_sum)

    return maximum_sum


numbers = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

print(max_subarray_sum(numbers))
# Expected: 6