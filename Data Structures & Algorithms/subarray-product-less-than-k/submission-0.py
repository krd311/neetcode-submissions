class Solution:
    def numSubarrayProductLessThanK(self, nums: List[int], k: int) -> int:
        l = 0
        curr = 1
        ret = 0

        for r in range(len(nums)):
            print(curr, l, r)
            curr *= nums[r]

            while curr >= k and r-l + 1 > 0:
                curr //= nums[l]
                l += 1
            
            if curr < k:
                ret += r - l + 1

            

        return ret