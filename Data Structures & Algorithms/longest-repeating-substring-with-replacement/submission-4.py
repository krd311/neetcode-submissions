class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        res = 0
        sub = ""

        '''
        - loop through
        - keep note of letter freqs in current substring
        - see if we can replace the least common with the most common letter k times. if we can, then valid window is of r - l + k len

        '''
        freqs = defaultdict(int)

        for r in range(len(s)):
            freqs[s[r]] += 1

            mostCommon = max(freqs.values())

            # get number elements and the number of elements that are not the most common
            # check if we can replace all of them
            numToReplace = r - l + 1 - mostCommon
            if numToReplace <= k:
                res = max(res, r-l+1)
            else:
                freqs[s[l]] -= 1 
                l += 1
                

        return res