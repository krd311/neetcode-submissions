class Solution:
    def getHappyString(self, n: int, k: int) -> str:
        '''
        - maybe we can consider constructing the list of happy strings on len n, up to kth
        - since it's ordered we might need to make all and then sort
        '''

        choices = ['a', 'b', 'c']
        num = 0

        def backtrack(path):
            nonlocal num
            if len(path) > n:
                return

            if len(path) == n:
                num += 1
                if num == k:
                    return path
                return            
        
            for i in range(len(choices)):
                if len(path) > 0 and path[-1] == choices[i]:
                    continue
                res = backtrack(path + choices[i])
                if res:
                    return res
            
            if num < k:
                return ""
            

        return backtrack("")