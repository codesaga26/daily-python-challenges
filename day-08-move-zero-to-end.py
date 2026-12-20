# Task 08: Move All Zeros to the End

# The problem
# Given an integer list, move all zeros to the end while maintaining the relative order of non-zero elements.

# You must modify the original list.

# Example 1
# numbers = [0, 1, 0, 3, 12]
# Expected:[1, 3, 12, 0, 0]

# Example 2
# numbers = [0, 0, 1]
# Expected:[1, 0, 0]

# Example 3
# numbers = [1, 2, 3]
# Expected:[1, 2, 3]

# Rules
# 1. Don't create another list.
# 2. Don't use sort() or sorted().
# 3. Preserve the order of non-zero elements.
# 4. Modify the original list.
# 5. Aim for O(n) time complexity.

numbers = [0, 1, 0, 3, 12]

write = 0

for num in numbers:
    if num != 0:
        numbers[write] = num
        write += 1

for i in range(write, len(numbers)):
    numbers[i] = 0

print(numbers)