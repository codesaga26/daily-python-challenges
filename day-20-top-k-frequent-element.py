# Task 20 — Top K Frequent Elements
# Problem: Given an integer array and an integer k, return the k most frequent elements.

# Example:
# numbers = [1, 1, 1, 2, 2, 3]
# k = 2


# Expected output:
# [1, 2]


# Rules:
# - Return the k most frequent elements.
# - Each element should appear only once in the result.
# - Aim for better than O(n²) time complexity.

def frequent_elements(numbers, k):
    frequency = {}

    for num in numbers:
        frequency[num] = frequency.get(num, 0) + 1

    sorted_items = sorted(
        frequency.items(),
        key = lambda item: item[1],
        reverse = True
    )

    return [num for num, count in sorted_items[:k]]

numbers = [1, 1, 1, 2, 2, 3, 3, 3]
k = 2

print(frequent_elements(numbers, k))