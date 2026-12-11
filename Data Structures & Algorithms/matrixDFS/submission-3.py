class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        visited = set()
        dirs = [(0,1), (1,0), (-1,0), (0,-1)]
        rows, cols = len(grid), len(grid[0])

        def dfs(r,c):
            if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == 1 or (r,c) in visited:
                return 0

            if (r,c) == (rows - 1, cols -1):
                return 1

            tot = 0
            visited.add((r,c))
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                tot += dfs(nr, nc)
            visited.remove((r,c))

            return tot

        return dfs(0,0)
        