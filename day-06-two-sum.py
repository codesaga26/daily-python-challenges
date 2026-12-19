# Task 06: Two Sum

# Problem:
# Given an array of integers nums and an integer target, return the indices of two numbers whose sum equals the target.

# Example:
# nums = [2, 7, 11, 15]
# target = 9
# Expected output:[0, 1]

# Because:
# nums[0] + nums[1] = 2 + 7 = 9

# Rules
# 1. Don't use nested loops.
# 2. Don't use external libraries.
# 3. Aim for O(n) time complexity.
# 4. Return the indices, not the actual numbers.
# 5. Assume exactly one valid answer exists.

# ------------------------------------------------------

def two_sum(nums, target):
    pairs = []
    seen = {}

    for index, num in enumerate(nums):
        complement = target - num

        if complement in seen:
            pairs.append([seen[complement],index])
        
        seen[num] = index

    return pairs

nums = [5, 7, 1, 4, 11, 2, 15]
target = 9

print(two_sum(nums, target))

