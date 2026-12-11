class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        ret = []
        nums.sort()

        def backtrack(i, path):
            if i == len(nums):
                ret.append(path[::])
                return
            
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()

            n = i
            while n < len(nums) and nums[n] == nums[i]:
                n += 1

            backtrack(n, path)

        backtrack(0, [])

        return ret