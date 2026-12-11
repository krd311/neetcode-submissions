class Solution:
    def maxFrequency(self, nums: List[int], k: int) -> int:
        res = float("-inf")
        nums.sort()
        l = 0

        '''
        - loop through array
        - if 
        '''

        freqs = defaultdict(int)
        cost = 0
        for r in range(len(nums)):
            cost += nums[r]

            # while the total cost is greater than the cost plus budget
            while nums[r] * (r - l + 1) > cost + k:
                cost -= nums[l]
                l += 1

            res = max(res, r-l + 1)
            

        return res