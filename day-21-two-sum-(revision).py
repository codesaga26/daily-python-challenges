# Question 1/40 — Two Sum (Revision)

# Problem: Given an array of integers and a target, return the indices of two numbers that add up to the target.

# numbers = [3, 2, 4, 7, 8, 1]
# target = 9

# Expected output:
# [0, 3]

# Rules:
# - You cannot use the same element twice.
# - Return indices, not values.
# - Aim for O(n) time complexity.

def twoSum(nums, target):

    seen = {}

    for index, num in enumerate(nums):
        compliment = target - num

        if compliment in seen:
            return (seen[compliment], index)
        
        seen[num] = index


numbers = [3, 2, 4, 7, 8, 1]
target = 9
print(twoSum(numbers, target))