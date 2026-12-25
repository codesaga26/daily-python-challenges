# Question 2/40 — Group Anagrams

# Given a list of strings, group all anagrams together.

# Example:
# words = ["eat", "tea", "tan", "ate", "nat", "bat"]


# Expected output (group order doesn't matter):
# [
#     ["eat", "tea", "ate"],
#     ["tan", "nat"],
#     ["bat"]
# ]

def group_anagrams(words):
    groups = {}

    for word in words:
        key = "".join(sorted(word))

        if key not in groups:
            groups[key] = [word]
            continue

        groups[key] += [word]

    return list(groups.values())

words = ["eat", "tea", "tan", "ate", "nat", "bat"]
print(group_anagrams(words))