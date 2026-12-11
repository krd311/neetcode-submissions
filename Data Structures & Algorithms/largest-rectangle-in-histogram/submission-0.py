class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []

        '''
        - loop through heights and note the max area seen so far
        - in the stack we need to maintain heights that are larger
        - area = (r - l + 1) * min height in the interval 
        '''

        res = 0

        for r in range(len(heights)):
            l = r
            while stack and stack[-1][1] > heights[r]:
                # find the area of the rectangle up to the old max height
                l = stack[-1][0]
                res = max(res, (r - l) * stack[-1][1])
                stack.pop()
            stack.append((l, heights[r])) 

        while stack:
            res = max(res, (len(heights) - stack[-1][0]) * stack[-1][1])
            stack.pop()
        
        return res


