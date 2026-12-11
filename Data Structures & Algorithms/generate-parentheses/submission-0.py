class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        ret = []

        '''
        - we can only have n amount of opening brackets
        - once we close one, we add 1 to ct
        - num of cl must be equal to or less than n

        '''

        def backtrack(soFar, cl, op, ct):
            if op > n:
                return

            if cl > op:
                return
            
            if ct == n:
                ret.append(soFar[::])
                return

            soFar += ")"
            backtrack(soFar, cl+1, op, ct + 1)
            soFar = soFar[:-1]

            # now what if we add an close instead
            soFar += "("
            backtrack(soFar, cl, op + 1, ct)


            '''if op > cl:
                soFar += ")"
                backtrack(soFar, cl + 1, op, ct + 1)
                soFar = soFar[:-1]
                soFar += "("
                backtrack(soFar, cl, op + 1, ct)
            elif op == cl:
                soFar += "("
                backtrack(soFar, cl, op + 1, ct)
                soFar(soFar[:-1])              
            '''
            

            


        backtrack("", 0, 0, 0)

        return ret