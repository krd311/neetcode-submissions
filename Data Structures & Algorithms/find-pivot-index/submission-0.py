class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        prefix = []
        reversePrefix = []

        total = 0
        for num in nums:
            total += num
            prefix.append(total)
        
        total = 0
        for i in range(len(nums) - 1, -1 ,-1):
            total += nums[i]
            reversePrefix.append(total)

        reversePrefix.reverse()

        for j in range(len(prefix)):
            if prefix[j] == reversePrefix[j]:
                return j
        return -1