class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre = [1]

        for i in range(1, len(nums)):
            pre.append(pre[i - 1] * nums[i-1])

        preRev = [1] * len(nums)
        for j in range(len(nums) - 2, -1 ,-1):
            preRev[j] = preRev[j+1] * nums[j + 1]
        
        ret = []

        for k in range(len(nums)):
            ret.append(pre[k] * preRev[k])

        return ret