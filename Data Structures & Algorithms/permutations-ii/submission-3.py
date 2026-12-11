class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        ret = []
        visited = set()

        def backtrack(path):
            if len(path) == len(nums):
                if path not in ret:
                    ret.append(path[::])
                return
            
            for i in range(len(nums)):
                if i not in visited:
                    if path not in ret:
                        path.append(nums[i])
                        visited.add(i)
                        backtrack(path)
                        path.pop()
                        visited.remove(i)

        backtrack([])

        return ret