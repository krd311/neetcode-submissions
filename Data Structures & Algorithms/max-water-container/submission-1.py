class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights)-1
        best = float("-inf")
        while l <r:
            area = (r - l) * min(heights[l], heights[r])
            
            best = max(best, area)
            if heights[r] < heights[l]:
                r -= 1
            elif heights[r] > heights[l]:
                l += 1
            elif heights[r] == heights[l]:
                r-=1
                l+=1
        return best
