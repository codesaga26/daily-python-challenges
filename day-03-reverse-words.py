# Task 03: — Reverse Words in a Sentence

# Problem: Reverse the order of words in a sentence, without reversing the individual words.

# Example:
# sentence = "Python is fun to learn"
# Expected output:"learn to fun is Python"

# Rules:
# 1. Don't use [::-1].
# 2. Don't use reversed().
# 3. Don't use external libraries.
# 4. Handle extra spaces sensibly.

# --------------------------------------------------------------

sentence = "Python is fun to learn"
words = sentence.split()

for i in range(len(words)//2):
    words[i], words[-(i+1)] = words[-(i+1)], words[i]

new_sentence = " ".join(words)

print(new_sentence)