class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        ret = []

        numDots = 0

        def backtrack(i, path):
            nonlocal numDots
            if i >= len(s):
                if i == len(s) and numDots == 4:
                    print(path, numDots)
                    ret.append(".".join(path[::]))
                return

            for j in range(len(s)):
                if (len(s[i:j + 1]) > 1 and s[i:j + 1][0] == "0") or not (len(s[i:j + 1]) > 0  and (0 <= int(s[i:j + 1]) <= 255)): 
                    continue

                if numDots < 4:
                    path.append(s[i:j + 1])
                    numDots += 1
                    backtrack(j + 1, path)
                    numDots -= 1
                    path.pop() 

        backtrack(0, [])

        return ret 