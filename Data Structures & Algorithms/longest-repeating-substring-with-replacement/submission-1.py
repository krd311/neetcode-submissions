class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        window = defaultdict(int)
        ret = 0

        for r in range(len(s)):
            c = s[r] 
            window[c] += 1
            freqs = window.items()
            letter, count = max(freqs, key = lambda x : x[1])

            while r - l + 1 - count > k:
                window[s[l]] -= 1
                l += 1
            ret = max(ret, r - l + 1)
        return ret
