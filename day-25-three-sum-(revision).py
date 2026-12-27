# Q5/40 — 3Sum (Revision)

# Problem
# Given an integer array nums, find all unique triplets whose sum equals zero.

# Example:
# nums = [-1, 0, 1, 2, -1, -4]

# Expected output:
# [
#     [-1, -1, 2],
#     [-1, 0, 1]
# ]


def threeSum(nums):
    n = len(nums)
    triplets = []

    for i in range(n):
        if i > 0 and nums[i] == nums[i-1]:
            continue

        fixed = nums[i]
        left = i + 1
        right = n - 1

        while left < right:
            total = fixed + nums[left] + nums[right]

            if total == 0:
                triplets.append([fixed, nums[left], nums[right]])
                left += 1
                right -= 1

                while left < right and nums[left] == nums[left - 1]:
                    left += 1

                while left < right and nums[right] == nums[right + 1]:
                    right -= 1

            elif total < 0:
                left += 1
            else:
                right -= 1

    return triplets


nums = [-1, 0, 1, 2, -1, -4]
nums.sort()
print(threeSum(nums))

nums = [-2, 0, 0, 0, 2, 2]
nums.sort()
print(threeSum(nums))