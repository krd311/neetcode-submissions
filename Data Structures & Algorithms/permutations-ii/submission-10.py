class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        ret = []
        nums.sort()
        visited = set()

        def backtrack(path):
            if len(path) == len(nums):
                ret.append(path[::])
                return
            
            for i in range(len(nums)):
                if i not in visited:
                    if i > 0 and nums[i - 1] == nums[i] and i-1 in visited:
                        continue
                    path.append(nums[i])
                    visited.add(i)
                    backtrack(path)
                    path.pop()
                    visited.remove(i)

        backtrack([])

        return ret