class Solution:
    def maxArea(self, heights: List[int]) -> int:
        ret = -1 
        currMax = -1
        l, r = 0, len(heights) - 1

        def getArea(l, r):
            return ((r - l)) * min(heights[l], heights[r])

        '''
        - move l or r depending on which would help us more
        '''

        ret = max(ret, getArea(l,r))

        while l < r:
            if heights[l] > heights[r]:
                r -= 1
            elif heights[l] < heights[r]:
                l += 1
            else:
                l += 1
                r -= 1
            ret = max(ret, getArea(l,r))
        return ret
