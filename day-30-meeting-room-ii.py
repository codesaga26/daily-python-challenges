# Q30 — Meeting Rooms II

# You are given meeting intervals:
# intervals = [[0, 30], [5, 10], [15, 20]]


# Each interval represents [start, end].

def minMeetingRooms(intervals):
    starts = sorted(interval[0] for interval in intervals)
    ends = sorted(interval[1] for interval in intervals)

    rooms = 0
    max_rooms = 0
    end_pointer = 0

    for start in starts:
        if start >= ends[end_pointer]:
            rooms -= 1
            end_pointer += 1

        rooms += 1

        max_rooms = max(max_rooms, rooms)

    return max_rooms

intervals = [[0, 30], [5, 10], [15, 20]]
print(minMeetingRooms(intervals))  # 2