class Solution:
    def getHappyString(self, n: int, k: int) -> str:
        '''
        - maybe we can consider constructing the list of happy strings on len n, up to kth
        - since it's ordered we might need to make all and then sort
        '''

        choices = ['a', 'b', 'c']
        numStrs = 0
        def backtrack(choiceInd, currString):
            nonlocal numStrs
            if len(currString) > n:
                return
            
            if len(currString) == n:
                numStrs += 1
                print(currString, numStrs)
    
                if numStrs == k:
                    return currString
                
                if numStrs < k:
                    return ""
                return ""

            for c in range(len(choices)):
                # make sure prior letter is not the same as the one we are about to add
                if len(currString) > 0 and currString[-1] == choices[c]:
                    continue
                res = backtrack(c, currString + choices[c])
                if res:
                    return res

        return backtrack(0,"") or ""


