class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        res = []

        intervals.sort()

        runningStart, runningEnd = intervals[0][0], intervals[0][1]
        for i in range(1, len(intervals)):
            currStart, currEnd = intervals[i][0], intervals[i][1]

            # if the next interval starts after this one ends
            # no overlap, so just add
            if currStart > runningEnd:
                res.append([runningStart, runningEnd])
                runningStart = currStart
                runningEnd = currEnd
                continue

            elif runningStart <= currEnd:
                runningStart = min(currStart, runningStart)
                runningEnd = max(currEnd, runningEnd)
        
        res.append([runningStart, runningEnd])
        return res
            