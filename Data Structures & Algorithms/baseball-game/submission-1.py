class Solution:
    def calPoints(self, operations: List[str]) -> int:
        ans = []
        opps = {"+", "D", "C"}
        for c in operations:
            if c not in opps:
                ans.append(int(c))
            elif c == "D":
                ans.append(ans[-1] * 2)
            elif c == "+":
                f = ans[-1]
                s = ans[-2]
                ans.append(f + s)
            elif c == "C":
                ans.pop()

        ret = 0
        for n in ans:
            ret += n
        return ret
