class Solution:
    def equalSubstring(self, s: str, t: str, maxCost: int) -> int:
        l = 0
        res = float('-inf')
        cost = 0 

        for r in range(len(s)):
            while cost > maxCost:
                cost -= abs(ord(s[l]) - ord(t[l]))
                l += 1

            cost += abs(ord(s[r]) - ord(t[r]))
            if cost <= maxCost:
                res = max(res, r - l + 1)
        
        if res == float("-inf"):
            return 0
        return res
