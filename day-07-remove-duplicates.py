# Task 07: Remove Duplicates from a List

# Problem
# Given a list of integers, remove duplicate elements while preserving the original order.

# Example 1
# numbers = [1, 2, 2, 3, 4, 4, 5]
# Expected:[1, 2, 3, 4, 5]

# Example 2
# numbers = [5, 5, 3, 2, 3, 1]
# Expected:[5, 3, 2, 1]


# Rules
# 1. Don't use set() directly to convert the list.
# 2. Don't use dict.fromkeys().
# 3. Preserve the original order.
# 4. Create a function named remove_duplicates().
# 5. Aim for O(n) time complexity.

# -------------------------------------------------------------

def remove_duplicates(numbers):
    unique_list = []

    for num in numbers:
        if num not in unique_list:
            unique_list.append(num)

    return unique_list

numbers = [5, 5, 3, 2, 3, 1]
print(remove_duplicates(numbers))