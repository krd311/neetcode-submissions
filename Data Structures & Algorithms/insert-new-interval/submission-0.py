class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        newStart, newEnd = newInterval[0], newInterval[1]

        '''
        - if the interval we are inserting starts before a given interval ends, it is within
        - if it ends inside another interval, then it is part of that as well

        '''
        res = [] 

        for i in range(len(intervals)):
            currStart, currEnd = intervals[i][0], intervals[i][1]
            toInsert = [currStart, currEnd]
            # starts before
            if newEnd < currStart:
                res.append([newStart,newEnd])
                res += intervals[i:]
                return res
            # starts after
            elif newStart > currEnd:
                res.append([currStart, currEnd])
            else:
                newStart = min(newStart, currStart)
                newEnd = max(newEnd, currEnd)

        res.append([newStart, newEnd])
        return res

