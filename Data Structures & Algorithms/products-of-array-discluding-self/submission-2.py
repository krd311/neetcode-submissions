class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre = [1]
        suf = 1

        for i in range(1, len(nums)):
            pre.append(pre[i - 1] * nums[i-1])

        for j in range(len(nums) - 1, -1, -1):
            pre[j] = pre[j] * suf
            suf = suf * nums[j]
        return pre