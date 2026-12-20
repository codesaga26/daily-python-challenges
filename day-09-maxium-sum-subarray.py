# Task 09: Maximum Sum Subarray of Size K

# The problem
# Given an array of integers and a number k, find the maximum sum of any contiguous subarray of size k.

# Example:
# numbers = [2, 1, 5, 1, 3, 2]
# k = 3
# Expected output: 9

# Explanation:

# Possible windows:
# Subarray	Sum
# [2, 1, 5]	8
# [1, 5, 1]	7
# [5, 1, 3]	9
# [1, 3, 2]	6
# Maximum sum = 9.

numbers = [2, 1, 5, 1, 3, 2]

k = 3

window_sum = sum(numbers[:k])
maximum_sum = window_sum

for i in range(k,len(numbers)):

    outgoing = numbers[i-k]
    incoming = numbers[i]

    window_sum = window_sum - outgoing + incoming

    if window_sum > maximum_sum:
        maximum_sum = window_sum

print(maximum_sum)