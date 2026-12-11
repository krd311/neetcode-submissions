class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l = 0

        res = float("inf")
        total = 0
        for r in range(len(nums)):
            total += nums[r]

            while total >= target:
                res = min(res, r - l + 1)

                total -= nums[l]
                l += 1
            print(total)
        if res != float("inf"):
            return res
        else:
            return 0