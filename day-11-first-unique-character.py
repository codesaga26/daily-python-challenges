# Task 11: First Non-Repeating Character 🔥

# Problem
# Given a string, find the first character that appears only once.

# If no such character exists, return None.

# Examples:
# Input	                Output
# """aabbcde"""	        'c'
# """aabb"""	        None
# """leetcode"""	    'l'
# """swiss"""	        'w'

def first_unique(s):
    seen = {}

    for char in s:
        seen[char] = seen.get(char, 0) + 1

    for char, value in seen.items():
        if value == 1:
            return char

    return None

s = "swiss"
print(first_unique(s))