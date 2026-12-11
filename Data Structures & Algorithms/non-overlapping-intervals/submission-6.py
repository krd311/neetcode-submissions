class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        res = 0
        runningStart, runningEnd = intervals[0]

        for i in range(1, len(intervals)):
            currStart, currEnd = intervals[i]
            
            if currStart < runningEnd:
                res += 1
                runningStart = currStart
                runningEnd = min(currEnd,runningEnd)
            else:
                runningStart, runningEnd = currStart, currEnd
        return res