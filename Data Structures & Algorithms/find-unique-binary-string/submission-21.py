class Solution:
    def findDifferentBinaryString(self, nums: List[str]) -> str:
        choices = ["0", "1"]

        def backtrack(i, path):
            if i > len(nums):
                return
            #print(path, nums[i])
            if path not in nums and len(path) == len(nums):
                return path

            for c in range(len(choices)):
                res = backtrack(i + 1, path + choices[c])
                if res:
                    return res

        return backtrack(0, "")