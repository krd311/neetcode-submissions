class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        ret = []
        nums.sort()
        visited = set()

        def backtrack(i, path):
            if len(path) == len(nums):
                ret.append(path[::])
                return
        
            for x in range(len(nums)):
                if x in visited:
                    continue

                if x > 0 and nums[x] == nums[x - 1] and x - 1 not in visited:
                    continue

                path.append(nums[x])
                visited.add(x)
                backtrack(x, path)
                visited.remove(x)
                path.pop()

        backtrack(0, [])


        return ret