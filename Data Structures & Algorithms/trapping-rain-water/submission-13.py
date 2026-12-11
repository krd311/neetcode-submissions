class Solution:
    def trap(self, height: List[int]) -> int:
        l, r = 0, 1

        '''
        - r must meet or exceed l
        - once we find a value that does, get water vol in interval (r - l) * min l ,r
        - then set l = r
        - increment r
        '''

        ret = 0

        while r < len(height):
            if height[r] >= height[l]:
                area = 0
                for i in range(l + 1, r):
                    area += (min(height[l], height[r]) - height[i])
                ret += area
                l = r
            r += 1

        old = l
        r -= 1
        l = r - 1
        while l >= old:
            if height[r] <= height[l]:
                area = 0
                for i in range(l + 1, r):
                    area += (min(height[l], height[r]) - height[i])
                ret += area
                r = l
            l -=1
        return ret
