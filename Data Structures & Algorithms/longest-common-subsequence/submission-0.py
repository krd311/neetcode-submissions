class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        memo = []

        m, n = len(text1), len(text2) 

        row = [-1] * n
        for _ in range(m):
            memo.append(row[::])

        def dp(idx1, idx2, len1, len2):
            if idx1 >= len1 or idx2 >= len2:
                return 0
            if text1[idx1] == text2[idx2]:
                memo[idx1][idx2] = 1 + dp(idx1 + 1, idx2 + 1, len1, len2)
                return memo[idx1][idx2]
            if memo[idx1][idx2] != -1:
                return memo[idx1][idx2]

            # we can either advance the text1 or text2 pointer
            memo[idx1][idx2] = max(dp(idx1 + 1, idx2, len1, len2), dp(idx1, idx2 + 1, len1, len2))

            return memo[idx1][idx2]
            

        return dp(0,0,len(text1), len(text2))