class Solution:
    def lengthOfLongestSubstringTwoDistinct(self, s: str) -> int:
        counts = defaultdict(int)
        l = 0 
        res = 0

        '''
        - loop through string
        - if we come across a new letter and elements in windows is less than two, add element to window and move on
        - if we come across one that. causes len of window to hit 3, advance l until its back to len 2
        - set res to max of res and r - l + 1
        '''

        for r in range(len(s)):
            counts[s[r]] += 1

            while len(counts) > 2:
                counts[s[l]] -= 1
                if counts[s[l]] == 0:
                    del counts[s[l]]
                l += 1

            res = max(res, r - l + 1)

        return res