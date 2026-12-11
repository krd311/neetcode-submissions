class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        ret = []

        def backtrack(i,k, soFar):
            if i > n:
                if len(soFar) == k:
                    ret.append(soFar[::])
                return
            
            soFar.append(i)
            backtrack(i + 1, k, soFar)
            soFar.pop()
            backtrack(i + 1, k,soFar)

        backtrack(1,k,[])
        return ret