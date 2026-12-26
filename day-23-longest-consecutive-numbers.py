# Question 3/40 — Longest Consecutive Sequence

# Problem: Given an unsorted array of integers, find the length of the longest sequence of consecutive numbers.

# Example:
# numbers = [100, 4, 200, 1, 3, 2]

# Expected output:
# 4

# Because the longest consecutive sequence is:
# [1, 2, 3, 4]

# Rules:
# - The numbers don't need to be next to each other in the original array.
# - Aim for O(n) time complexity.
# - Try using a set.

def longestConsecutive(numbers):
    if not numbers:
        return 0

    number_set = set(numbers)
    longest = 0

    for num in number_set:
        if num - 1 not in number_set:
            current = num
            count = 1

            while current + 1 in number_set:
                current += 1
                count += 1

            longest = max(longest, count)

    return longest

numbers = [100, 4, 200, 1, 3, 2, 5, 6, 101, 102, 103, 104]
print(longestConsecutive(numbers))