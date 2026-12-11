class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ret = []

        def backtrack(soFar, i):
            if i == len(nums):
                return
            if sum(soFar) > target:
                return
            if sum(soFar) == target:
                ret.append(soFar[::])
                return
            soFar.append(nums[i])
            backtrack(soFar, i)
            soFar.pop()
            backtrack(soFar, i + 1)
        
        backtrack([], 0)

        return ret