class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        matchsticks.sort()
        matchsticks.reverse()

        '''
        - we can try to assume at first that we can use nums[i] as the side lens
        - if total / curr > 4, we need to take more
        - 
        '''

        total = sum(matchsticks)

        if total % 4 != 0:
            return False
        

        def backtrack(i, sides):
            if (sides[0] == sides[1] == sides[2] == sides[3]) and sides[0] != 0 and i >= len(matchsticks):
                return True
            
            if i >= len(matchsticks):
                return False


            for x in range(len(sides)):
                if sides[x] + matchsticks[i] <= total / 4:
                    sides[x] += matchsticks[i]
                    res = backtrack(i + 1, sides)
                    if res:
                        return res
                    sides[x] -= matchsticks[i]
            return False
        if backtrack(0, [0,0,0,0]):
            return True
        else:
            return False