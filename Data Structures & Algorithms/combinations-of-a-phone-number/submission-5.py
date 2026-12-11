class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        ret = []

        if not digits:
            return ret

        nums = {"2": ["a", "b", "c"],
                "3": ["d", "e", "f"],
                "4": ["g", "h", "i"],
                "5": ["j", "k", "l"],
                "6": ["m", "n", "o"],
                "7": ["p", "q", "r", "s"],
                "8": ["t", "u", "v"],
                "9": ["w", "x", "y", "z"]}

        def backtrack(i, path):
            if i >= len(digits):
                ret.append(path)
                return

            for x in range(len(nums[digits[i]])):
                c = nums[digits[i]][x]
                path += c
                backtrack(i + 1,path)
                path = path[:-1]


        backtrack(0, "")

        return ret