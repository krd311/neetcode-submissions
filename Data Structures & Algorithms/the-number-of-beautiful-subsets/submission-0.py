class Solution:
    def beautifulSubsets(self, nums: List[int], k: int) -> int:
        ct = 0
        nums.sort()

        def backtrack(i, curr):
            nonlocal ct
            if i >= len(nums):
                if len(curr) > 0:
                    ct += 1
                return
            
            if nums[i] - k not in curr:    
                curr.append(nums[i])
                backtrack(i+1, curr)
                curr.pop()
            backtrack(i + 1, curr)


        backtrack(0, [])

        return ct
