class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ret = []

        def backtrack(i, path, total):
            if total > target:
                return
            if i > len(nums):
                return
            if i == len(nums):
                if total == target:
                    ret.append(path[::])
                return
            
            path.append(nums[i])
            backtrack(i, path, total + nums[i])
            path.pop()
            backtrack(i + 1, path, total)

        backtrack(0, [], 0)

        return ret