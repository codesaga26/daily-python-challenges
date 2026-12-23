# Task 13: Valid Parentheses

# Problem
# Given a string containing brackets, determine whether the brackets are valid.

# The three types are:
# - ()
# - {}
# - []

# A string is valid when:
# 1. Every opening bracket has a matching closing bracket.
# 2. Brackets close in the correct order.

# Examples

# Input	        Output
# """()"""	    True
# """()[]{}"""	True
# """(]"""	    False
# """([{}])"""	True
# """((("""	    False

def is_valid(s):
    stacks = []

    pairs = {
        ")": "(",
        "}": "{",
        "]": "["
    }

    for char in s:
        if char in pairs.values():
            stacks.append(char)

        else:
            if not stacks:
                return False

            if stacks[-1] == pairs[char]:
                stacks.pop()
            else:
                return False

    return len(stacks) == 0

print(is_valid("()"))       # True
print(is_valid("()[]{}"))   # True
print(is_valid("(]"))       # False
print(is_valid("([{}])"))   # True
print(is_valid("((("))      # False