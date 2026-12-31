"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if len(intervals) == 0:
            return 0

        rawsort = sorted(intervals, key=lambda s: s.start)
        tuplesort = list(map(lambda x: (x.start, x.end), rawsort))

        needed = [0]
        for start, end in tuplesort:
            def tryit():
                for idx, available in enumerate(needed):
                    if available <= start:
                        needed[idx] = end
                        return
            
                needed.append(end)

            tryit()


        return len(needed)
        