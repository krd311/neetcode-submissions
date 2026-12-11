class Solution:
    def countBits(self, n: int) -> List[int]:
        ret = []

        def helper(n):
            ret = 0
            while n > 0:
                ret += (n % 2)
                n = n //2
            return ret 

        for i in range(n + 1):
            ret.append(helper(i))

        return ret