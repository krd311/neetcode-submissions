class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        '''
        - i + j + k == 0
        - -k = i + j
        '''

        d = dict()
        nums.sort()
        ret = []

        for i in range(len(nums) - 1):
            j, k = i + 1, len(nums) - 1
            while j < k:
                comb = nums[i] + nums[j] + nums[k]
                if comb == 0:
                    cand = [nums[i],nums[j],nums[k]]
                    if cand not in ret:
                        ret.append(cand)
                    k -= 1
                    j += 1
                elif comb > 0:
                    k -=1
                elif comb < 0:
                    j += 1
        return ret
