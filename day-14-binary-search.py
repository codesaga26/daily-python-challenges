# Task 14: Binary Search

# Given a sorted array, find the index of a target element.

# Example:
# numbers = [2, 4, 6, 8, 10, 12, 14]
# target = 10

# # Expected output: 4

# Rules:
# - Don't use index() or in to search.
# - Aim for O(log n) time complexity.
# - Use the Binary Search algorithm.

def binary_search(numbers, target):
    left_pointer = 0
    right_pointer = len(numbers) - 1

    while left_pointer <= right_pointer:
        middle_pointer = (left_pointer + right_pointer) // 2

        if numbers[middle_pointer] == target:
            return middle_pointer
        elif numbers[middle_pointer] < target:
            left_pointer = middle_pointer + 1
        else:
            right_pointer = middle_pointer - 1
    
    return -1

numbers = [2, 4, 6, 8, 10, 12, 14]
target = 11

print(binary_search(numbers, target))