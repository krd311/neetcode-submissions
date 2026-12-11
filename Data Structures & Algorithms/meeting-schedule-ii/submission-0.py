"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda x: x.start)

        heap = []
        res = 0

        for i in range(len(intervals)):
            start, end = intervals[i].start, intervals[i].end

            if heap and start >= heap[0]:
                heapq.heappop(heap)
            heapq.heappush(heap,end)
            res = max(res, len(heap))
        return res