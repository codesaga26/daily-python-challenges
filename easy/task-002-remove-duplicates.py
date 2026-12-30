# Task 002: Remove Duplicates
# Difficulty: Easy
#
# Problem:
#   Return a new list without duplicates, keeping the original order.
#
# Rules:
#   - set() is allowed for remembering, not as the whole answer
#   - Aim for one loop
#
# Time complexity:
# Space complexity:


def remove_duplicates(numbers):
    # Write your solution here
    seen = set()
    new_list = []

    for num in numbers:
        if num not in seen:
            seen.add(num)
            new_list.append(num)

    return new_list

# Tests
print(remove_duplicates([3, 1, 3, 2, 1]))  # [3, 1, 2]
print(remove_duplicates([5, 5, 5]))        # [5]
print(remove_duplicates([1, 2, 3]))        # [1, 2, 3]
print(remove_duplicates([]))               # []