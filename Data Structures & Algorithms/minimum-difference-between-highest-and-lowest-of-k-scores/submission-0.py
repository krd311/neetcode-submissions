class Solution:
    def minimumDifference(self, nums: List[int], k: int) -> int:
        res = float("inf")
        l = 0
        nums.sort()

        for r in range(len(nums)):
            if r - l + 1 > k:
                l += 1

            if r - l + 1 == k:
                sub = nums[l:r + 1]
                print(sub)
                res = min(res, sub[-1] - sub[0])
    
        return res