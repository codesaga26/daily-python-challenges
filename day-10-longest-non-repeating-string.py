# Task 10: Longest Substring Without Repeating Characters

# Problem:
# Given a string, find the length of the longest substring that contains no repeating characters.

# Example:
# s = "abcabcbb"
# Expected output:3

# Because "abc" is the longest substring without repeating characters.

# example:
# s = "bbbbb" 
# Expected output:1

# Another:
# s = "pwwkew"
# Expected output:3

# Because "wke" has length 3.

# Rules
# 1. Don't use set() to solve the entire problem.
# 2. Aim for O(n) time complexity.
# 3. Create a function longest_substring(s).
# 4. Return the length, not the substring.

def longest_substring(s):
    last_seen = {}
    left = 0
    maximum = 0

    for right in range(len(s)):
        char = s[right]

        if char in last_seen and last_seen[char] >= left:
            left = last_seen[char] + 1
            
        last_seen[char] = right
        maximum = max(maximum, right - left + 1)
            
    return maximum

s = "abcabcbb"
print(longest_substring(s))
