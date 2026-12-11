class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        ret = []

        nums = {"2": ["a", "b", "c"],
                "3": ["d", "e", "f"],
                "4": ["g", "h", "i"],
                "5": ["j", "k", "l"],
                "6": ["m", "n", "o"],
                "7": ["p", "q", "r", "s"],
                "8": ["t", "u", "v"],
                "9": ["w", "x", "y", "z"]}


        '''
        - given a number, we can pick only one of the letters that correspond to it
        - like 2 can only pick one of a, b, c
        - once we pick one, we call a backtrack with that choice and then try a path where we picked a different letter
        - i is index within number array but we need a way to track which index in digits we are at
        '''

        '''        def backtrack(i, digitInd, soFar):
            # if we have looked at all possible letters
            if digitInd >= len(digits):
                ret.append(soFar[::])
                return

            num = digits[digitInd]
            # 0, 0, ""

            if i >= len(nums[num]):
                backtrack(0, digitInd + 1, "")
                return

            # 
        
            # pick this num
            soFar += nums[num][i]
            backtrack(i, int(digits[digitInd]), soFar)

            # pick a different num
            soFar = soFar[:-1]
            backtrack(i + 1, int(digits[digitInd]), soFar)'''

        if not digits:
            return []

        def backtrack(choiceInd, digitInd, soFar):
            #print(choiceInd, digitInd, soFar)

            if digitInd >= len(digits):
                ret.append(soFar[::])
                return

            if choiceInd >= len(nums[digits[digitInd]]):
                return
                
            for i in range(len(nums[digits[digitInd]])):  
                soFar += nums[digits[digitInd]][i]
                backtrack(choiceInd, digitInd + 1, soFar)

                soFar = soFar[:-1]
            

        backtrack(0, 0, "")

        return ret