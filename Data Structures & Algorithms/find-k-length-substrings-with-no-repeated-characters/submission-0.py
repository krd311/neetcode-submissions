class Solution:
    def numKLenSubstrNoRepeats(self, s: str, k: int) -> int:
        ret = 0
        l = 0
        window = set()

        if k > len(s):
            return 0

        for r in range(len(s)):
            while s[r] in window:
                window.remove(s[l])
                l += 1

            window.add(s[r])

            if len(window) == k:
                ret += 1
                window.remove(s[l])
                l += 1



        return ret