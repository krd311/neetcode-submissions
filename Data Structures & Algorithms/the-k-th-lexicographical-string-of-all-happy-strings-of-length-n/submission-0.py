class Solution:
    def getHappyString(self, n: int, k: int) -> str:
        ret = ""

        '''
        - maybe we can consider constructing the list of happy strings on len n, up to kth
        - since it's ordered we might need to make all and then sort
        '''

        choices = ['a', 'b', 'c']
        col = []

        def backtrack(choiceInd, strNum, currString):
            if len(currString) > n:
                return
            
            if len(currString) == n:
                print(currString, strNum)
                col.append(currString)
                '''if strNum == k:
                    return currString'''

            for c in range(len(choices)):
                # make sure prior letter is not the same as the one we are about to add
                if len(currString) > 0 and currString[-1] == choices[c]:
                    continue
                backtrack(c, strNum + 1, currString + choices[c])

        backtrack(0,1,"")
        if len(col) < k:
            return ""
        return col[k - 1]

