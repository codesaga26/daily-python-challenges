# Q26 — Product of Array Except Self

# Problem
# Given an integer array nums, return an array where each element is the product of all other elements except itself.

# Example:
# nums = [1, 2, 3, 4]

# Output:
# [24, 12, 8, 6]


# Explanation:
# - Index 0: 2 × 3 × 4 = 24
# - Index 1: 1 × 3 × 4 = 12
# - Index 2: 1 × 2 × 4 = 8
# - Index 3: 1 × 2 × 3 = 6

# Your rules
# - Don't use division.
# - Aim for O(n) time complexity.
# - Try to use O(1) extra space, excluding the output array.

def productElement(nums):
    n = len(nums)
    ans = [1]*n

    prefix = 1
    for i in range(n):
        ans[i] = prefix
        prefix *= nums[i]

    suffix = 1
    for i in range(n-1, -1, -1):
        ans[i] *= suffix
        suffix *= nums[i]

    return ans

nums = [1, 2, 3, 4]
print(productElement(nums))