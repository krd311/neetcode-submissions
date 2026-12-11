class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0 
        window = set()
        ret = 0
        for r in range(len(s)):
            c = s[r]

            while c in window:
                window.remove(s[l])
                l += 1
            ret = max(ret, r - l + 1)

            window.add(c)

        return ret