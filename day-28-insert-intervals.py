# Q28 — Insert Interval

# Given:
# intervals = [[1,3], [6,9]]
# newInterval = [2,5]

# Expected output:
# [[1,5], [6,9]]

def insert_intervals(intervals, newInterval):
    merged = []

    for interval in intervals:
        if interval[1] < newInterval[0]:
            merged.append(interval)

        elif interval[0] > newInterval[1]:
            merged.append(newInterval)
            newInterval = interval

        else:
            newInterval[0] = min(newInterval[0], interval[0])
            newInterval[1] = max(newInterval[1], interval[1])

    merged.append(newInterval)

    return merged

intervals = [[1,3], [6,9]]
newInterval = [2,5]

print(insert_intervals(intervals, newInterval))