class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []

        def backtrack(i, soFar):
            if len(soFar) == len(nums) and soFar not in res:
                res.append(soFar[::])
                return

            if i == len(nums):
                return

            for num in nums:
                if num not in soFar:
                    soFar.append(num)
                    backtrack(i + 1, soFar)
                    soFar.pop()

        backtrack(0,[])

        return res