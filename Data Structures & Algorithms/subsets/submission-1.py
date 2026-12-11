class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        ret = []
        def backtrack(curr, i):
            if i == len(nums):
                ret.append(curr[::])
                return
            curr.append(nums[i])
            backtrack(curr, i + 1)
            curr.pop()
            backtrack(curr, i + 1)
            
        
        backtrack([], 0)
        return ret