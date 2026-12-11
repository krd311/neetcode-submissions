class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l = 0
        windowSum = 0
        ret = float("inf")
        found = False
        for r in range(len(nums)):
            
            windowSum += nums[r]

            while windowSum >= target:
                ret = min(ret, r - l + 1)
                windowSum -= nums[l]
                l += 1
                found = True

        if not found:
            return 0
        return ret