# Q4/40 — Valid Palindrome

# Problem
# Given a string, determine whether it is a palindrome.

# A palindrome reads the same forward and backward.

# Important rules:
# - Ignore uppercase/lowercase differences.
# - Ignore spaces and punctuation.
# - Consider only letters and numbers.

# Examples
# "racecar"          # True
# "Madam"            # True
# "A man, a plan, a canal: Panama"  # True
# "hello"            # False
# "12321"            # True

def isPalindrome(s):
    s= "".join(char.lower() for char in s if char.isalnum())

    n = len(s)//2

    for i in range(n):
        if s[i] != s[-1-i]:
            return False

    return True

s = "OP"
print(isPalindrome(s))