# Task 12: Merge Two Sorted Arrays

# Problem
# You are given two sorted lists. Merge them into one sorted list without using sort() or sorted().

# Example 1:
# arr1 = [1, 3, 5, 7]
# arr2 = [2, 4, 6, 8]
# Output:[1, 2, 3, 4, 5, 6, 7, 8]

# Example 2:
# arr1 = [1, 4, 9]
# arr2 = [2, 3, 10]
# Output:[1, 2, 3, 4, 9, 10]

# Rules:
# 1. Don't use sort() or sorted().
# 2. Don't use nested loops.
# 3. Aim for O(n + m) time complexity.

def merge_sorted(arr1, arr2):

    merged_arr = []

    i = 0
    j = 0

    while i < len(arr1) and j < len(arr2):
        if arr1[i] < arr2[j]:
            merged_arr.append(arr1[i])
            i += 1

        else:
            merged_arr.append(arr2[j])
            j += 1

    while i < len(arr1):
        merged_arr.append(arr1[i])
        i += 1

    while j < len(arr2):
        merged_arr.append(arr2[j])
        j += 1

    return merged_arr

arr1 = [1, 2, 3]
arr2 = [4, 5, 6]

print(merge_sorted(arr1, arr2))