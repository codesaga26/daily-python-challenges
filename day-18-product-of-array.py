# Task 18: Product of Array Except Self

# Problem:
# Given an integer array numbers, return a new array where each element is the product of all the other elements, excluding itself.

# Example:
# numbers = [1, 2, 3, 4]

# Expected output:
# [24, 12, 8, 6]

# Explanation:
# - Index 0 → 2 × 3 × 4 = 24
# - Index 1 → 1 × 3 × 4 = 12
# - Index 2 → 1 × 2 × 4 = 8
# - Index 3 → 1 × 2 × 3 = 6

# Rules:
# - Don't use division.
# - Aim for O(n) time complexity.
# - Try to solve it using prefix and suffix products.

def product_except_self(numbers):
    n = len(numbers)
    result = [1]*n

    prefix = 1
    for i in range(n):
        result[i] = prefix
        prefix *= numbers[i]

    suffix = 1
    for i in range(n-1,-1,-1):
        result[i] *= suffix
        suffix *= numbers[i]
        
    return result

numbers = [1, 2, 3, 4]
print(product_except_self(numbers))
# Expected: [24, 12, 8, 6]
