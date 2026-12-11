class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        minRet = nums[0]
        maxRet = nums[0]
        currMin = 0
        currMax = 0

        for num in nums:
            currMin = min(num, currMin + num)
            currMax = max(num, currMax + num)

            minRet = min(minRet, currMin)
            maxRet = max(maxRet, currMax)

        if maxRet < 0:
            return maxRet
        return max(sum(nums) - minRet, maxRet)