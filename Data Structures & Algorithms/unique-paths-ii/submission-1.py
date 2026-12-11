class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        memo = []

        m, n = len(obstacleGrid), len(obstacleGrid[0]) 

        row = [-1] * n

        for _ in range(m):
            memo.append(row[::])

        def dp(i, j, m, n):
            if i >= m or j >= n:
                return 0
            if obstacleGrid[i][j] == 1:
                memo[i][j] = 0
                return 0
            if i == m - 1 and j == n - 1:
                return 1
            if memo[i][j] != -1 :
                return memo[i][j]
            
            memo[i][j] = dp(i + 1, j, m, n) + dp(i, j+ 1, m, n)
            return memo[i][j]

        return dp(0,0,m,n)