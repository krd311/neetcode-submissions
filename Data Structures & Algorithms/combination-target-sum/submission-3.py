class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ret = []

        def backtrack(i, path, tot):
            if tot == target:
                ret.append(path[::])
                return
            if tot > target or i >= len(nums):
                return

            path.append(nums[i])
            backtrack(i, path, tot + nums[i])
            path.pop()
            backtrack(i + 1, path, tot)
            

        backtrack(0, [], 0)

        return ret