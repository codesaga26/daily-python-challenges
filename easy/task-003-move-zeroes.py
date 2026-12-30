# Task 003: Move Zeroes
# Difficulty: Easy
#
# Problem:
#   Move all zeroes to the end, keeping the order of the other numbers.
#
# Rules:
#   - Change the list in place (no new list)
#   - Don't use sort() or remove()
#
# Time complexity: O(n)
# Space complexity: O(1)


def move_zeroes(numbers):
    # Write your solution here
    pointer = 0
    for num in numbers:
        if num != 0:
            numbers[pointer] = num
            pointer += 1

    for i in range(pointer, len(numbers)):
        numbers[i] = 0

    return numbers


# Tests
print(move_zeroes([0, 1, 0, 3, 12]))  # [1, 3, 12, 0, 0]
print(move_zeroes([0, 0, 1]))         # [1, 0, 0]
print(move_zeroes([1, 2, 3]))         # [1, 2, 3]
print(move_zeroes([0, 0, 0]))         # [0, 0, 0]
print(move_zeroes([]))                # []