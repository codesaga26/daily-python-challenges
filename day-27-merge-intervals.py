# Q27 — Merge Intervals.

# Given:
# intervals = [[1,3], [2,6], [8,10], [15,18]]

# Expected output:
# [[1,6], [8,10], [15,18]]

def merged_intervals(intervals):
    intervals.sort()
    
    merged = [intervals[0]]
    for interval in intervals[1:]:
        last = merged[-1]

        if last[1] >= interval[0]:
            last[1] = max(last[1], interval[1])

        else:
            merged.append(interval)


    return merged


intervals = [[1,10], [2,3], [4,5], [6,8]]
print(merged_intervals(intervals))