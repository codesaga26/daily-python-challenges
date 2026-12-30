# Task 001: Second Largest Number
# Difficulty: Easy
#
# Problem:
#   Given a list of integers, print the second largest DISTINCT number.
#   If there isn't one, print None.
#
# Examples:
#   [10, 5, 20, 8, 20, 15]  -> 15
#   [4, 4, 4, 2, 2]         -> 2
#   [10, 10, 10]            -> None
#   [-5, -2, -9]            -> -5
#   []                      -> None
#
# Rules:
#   - No sort(), sorted(), max() or min()
#   - Use a single loop
#
# Time complexity:
# Space complexity:


def second_largest(numbers):
    # Write your solution here
    largest = float('-inf')
    second_largest = float('-inf')

    for num in numbers:
        if num > largest:
            second_largest = largest
            largest = num
        elif num < largest and num > second_largest:
            second_largest = num

    return None if second_largest == float('-inf') else second_largest


# Tests
print(second_largest([10, 5, 20, 8, 20, 15]))  # 15
print(second_largest([4, 4, 4, 2, 2]))         # 2
print(second_largest([10, 10, 10]))            # None
print(second_largest([-5, -2, -9]))            # -5
print(second_largest([]))                      # None