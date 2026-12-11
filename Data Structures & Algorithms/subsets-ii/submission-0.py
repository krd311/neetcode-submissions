class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ret = []

        def backtrack(i, soFar):
            if i == len(nums):
                ret.append(soFar[::])
                return
            
            soFar.append(nums[i])
            backtrack(i + 1, soFar)
            soFar.pop()

            curr = nums[i]
            while i < len(nums) and nums[i] == curr:
                i += 1
            backtrack(i, soFar)

            

        backtrack(0, [])

        return ret