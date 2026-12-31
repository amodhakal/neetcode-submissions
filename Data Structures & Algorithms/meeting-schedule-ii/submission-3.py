"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        rooms = []
        for room in sorted(intervals, key=lambda x: x.start):
            if rooms and rooms[0] <= room.start:
               heapq.heappop(rooms)

            heapq.heappush(rooms, room.end)

        return len(rooms)
        