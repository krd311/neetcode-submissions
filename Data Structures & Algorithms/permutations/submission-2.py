class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []

        def backtrack(i, path, visited):
            if len(path) == len(nums):
                res.append(path[::])
                return

            for i in range(len(nums)):
                if i not in visited:
                    path.append(nums[i])
                    visited.add(i)
                    backtrack(i, path, visited)
                    path.pop()
                    visited.remove(i)
            

        backtrack(0,[], set())

        return res