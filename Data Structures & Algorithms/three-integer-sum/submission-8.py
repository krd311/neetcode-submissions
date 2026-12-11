class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        '''
        - i + j + k == 0
        - -k = i + j
        '''

        d = dict()
        nums.sort()
        ret = []

        def grabNextUnique(letter, ind):
            if j >= len(nums) or k < 0:
                return 
            curr = nums[ind]
            if letter == "j":
                while ind < len(nums) and nums[ind] == curr:
                    ind += 1
                return ind
            elif letter == "k":
                while ind > 0 and nums[ind] == curr:
                    ind -=1 
                return ind

        for i in range(len(nums)):
            if nums[i - 1] == nums[i] and i > 0:
                continue
            j, k = i + 1, len(nums) - 1
            while j < k:
                comb = nums[i] + nums[j] + nums[k]
                if comb == 0:
                    cand = [nums[i],nums[j],nums[k]]
                    ret.append(cand)
                    k = grabNextUnique("k", k)
                    j = grabNextUnique("j", j)
                elif comb > 0:
                    k = grabNextUnique("k", k)
                elif comb < 0:
                    j = grabNextUnique("j", j)
        return ret
