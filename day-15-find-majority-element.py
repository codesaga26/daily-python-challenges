# Task 15: Find the Majority Element

# Problem:
# Given an array of integers, find the majority element.

# A majority element is an element that appears more than n/2 times, where n is the total number of elements.

# Example:
# numbers = [2, 2, 1, 1, 2, 2, 2]

# Expected output: 2

# Because:
# - Total elements = 7
# - 7 / 2 = 3.5
# - Number 2 appears 5 times.

def majority_element(numbers):
    n = len(numbers)

    frequency = {}
    for num in numbers:
        frequency[num] = frequency.get(num, 0) + 1

    for num, freq in frequency.items():
        if freq > n//2:
            return num

    return None

numbers = [2, 2, 1, 1, 2, 2, 2]

print(majority_element(numbers))