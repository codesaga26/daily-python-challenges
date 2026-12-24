# Task 19: Three total

# Problem:
# Given an integer array, find all unique triplets whose total is equal to zero.

# Example:
# numbers = [-1, 0, 1, 2, -1, -4]

# Expected output:
# [
#     [-1, -1, 2],
#     [-1, 0, 1]
# ]

# Rules:
# - Each triplet must contain three different indices.
# - Don't return duplicate triplets.
# - Aim for O(n²) time complexity.

def total_zero(numbers):
    n = len(numbers)

    triplets = []

    for i in range(n):
        if i > 0 and numbers[i] == numbers[i-1]:
            continue

        fixed = numbers[i]
        left = i + 1
        right = n - 1

        while left < right:
            total = fixed + numbers[left] + numbers[right]

            if total == 0:
                triplets.append([fixed, numbers[left], numbers[right]])
                    
                left += 1
                right -= 1

            elif total < 0:
                left += 1
            else:
                right -= 1
            
    return triplets

numbers = [-1, 0, 1, 2, -1, -4, 2]
numbers.sort()
print(total_zero(numbers))