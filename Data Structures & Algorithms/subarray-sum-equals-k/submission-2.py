class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        ret = 0

        total = 0
        d = defaultdict(int)
        d[0] = 1

        '''
        - [2, -1, 1, 2]
        - [2, 1, 2, 4]
        - k = 2
        - k = nums[i] + nums[j + 1]
        - nums[i] = k - num[j + 1]

        - there are two values in our prefix array such that equality is satisfied
        - loop through nums, maintain running sum. See if that running sum minus k is in the dict
        - if it is, then add freq to res
        - if not, add it to the dict with value 1
        '''


        for i in range(len(nums)):
            total += nums[i]

            if total - k in d:
                ret += d[total - k]
            d[total] += 1
        return ret