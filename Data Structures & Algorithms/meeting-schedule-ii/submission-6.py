"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:

        '''
        - we start at an interval, count = 1
        - if the next interval we encounter is within the running interval, then we need to make another room that is occupied from the start of the new interval util either the end of the running interval or the end of the curr, depending on which ends. when doing this coutn += 1 
        - keep track of the max amount of rooms we use at any given time
        - when to decrement count: when an interval finishes

        '''
        if not intervals:
            return 0

        #min heap, meaning the earliest endtime is here
        endTimes = []
        heapq.heapify(endTimes)

        res = 1

        intervals = sorted(intervals, key=lambda x : x.start)

        heapq.heappush(endTimes, intervals[0].end)

        for i in range(1, len(intervals)):
            currStart, currEnd = intervals[i].start, intervals[i].end

            if not endTimes or currStart < endTimes[0]:
                heapq.heappush(endTimes, currEnd)
            elif currStart >= endTimes[0]:
                heapq.heappop(endTimes)
                heapq.heappush(endTimes, currEnd)

            res = max(res, len(endTimes))

        return res