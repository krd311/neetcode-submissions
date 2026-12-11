class Solution:
    def findDifferentBinaryString(self, nums: List[str]) -> str:
        
        choices = ["0", "1"]
        k = len(nums)

        def backtrack(curr):
            if curr in nums or len(curr) > k:
                return

            if len(curr) == k:
                return curr

            for c in range(len(choices)):
                curr += choices[c]
                res = backtrack(curr)
                if res:
                    return res
                curr = curr[:-1]

        return backtrack("")

            
