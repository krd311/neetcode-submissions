class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        res = float("-inf")
        s = 0
        window = set()
        l = 0

        for r in range(len(nums)):
            while nums[r] in window:
                s -= nums[l]
                window.remove(nums[l])
                l += 1
            while (r - l) + 1 > k:
                s -= nums[l]
                window.remove(nums[l])
                l += 1
            
            window.add(nums[r])
            s += nums[r]
            if r - l + 1 == k:
                res = max(res, s)
            
        if res == float("-inf"):
            return 0
        return res

