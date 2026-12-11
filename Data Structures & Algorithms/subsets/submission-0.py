class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        ret = []
        subset = []

        def dfs(i):
            if i == len(nums):
                ret.append(subset[:])
                return
            
            subset.append(nums[i])
            dfs(i + 1)
            
            subset.pop()
            dfs(i + 1)
            if subset not in ret:
                ret.append(subset)
        dfs(0)
        return ret