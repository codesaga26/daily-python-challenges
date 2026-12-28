# Q29 — Task Scheduler

# You are given a list of tasks and a cooldown period n.

# Same tasks must have at least n intervals between executions. Each interval can execute one task or remain idle.

# Example:
# tasks = ["A", "A", "A", "B", "B", "B"]
# n = 2


# One valid schedule:
# A → B → idle → A → B → idle → A → B

# Total intervals = 8

from collections import Counter
def leastInterval(tasks, n):
    freq = Counter(tasks)

    max_freq = max(freq.values())

    count_max = sum(1 for value in freq.values() if value == max_freq)

    formula = (max_freq - 1) * (n + 1) + count_max

    return max(formula, len(tasks))
    

tasks = ["A", "A", "A", "B", "B", "B"]
n = 2

print(leastInterval(tasks, n))