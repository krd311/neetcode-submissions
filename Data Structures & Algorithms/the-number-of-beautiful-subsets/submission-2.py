class Solution:
    def beautifulSubsets(self, nums: List[int], k: int) -> int:
        ret = 0
        nums.sort()
        visited = set()
        def backtrack(i, path):
            nonlocal ret

            if i >= len(nums):
                if len(path) > 0:
                    ret += 1
                return

            if not (len(path) > 0 and (nums[i] + k in path or nums[i] - k in path)):
                path.append(nums[i])
                backtrack(i + 1, path)
                path.pop()
            backtrack(i + 1, path)

        backtrack(0, [])
        
        return ret