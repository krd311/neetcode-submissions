class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        ret = []

        def backtrack(curr, cl, op):
            print(curr, cl ,op)
            if cl == op and op == n:
                ret.append(curr)
                return
            if cl > op or op > n:
                return
            if cl < op:
                curr += ")"
                backtrack(curr, cl + 1, op)
                curr = curr[:-1]
                curr += "("
                backtrack(curr, cl, op + 1)
                return
            if op < n:
                curr += "("
                backtrack(curr, cl, op + 1)
                curr = curr[:-1]

            

            

        backtrack("", 0,0)

        return ret