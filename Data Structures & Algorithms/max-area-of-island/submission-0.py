class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        visited = set()
        dirs = [(1,0), (-1, 0), (0, -1), (0,1)]

        ret = 0

        def dfs(r,c):
            if r < 0 or r >= rows or c < 0 or c >= cols or (r,c) in visited or grid[r][c] == 0:
                return 0

            visited.add((r,c))

            total = 1
            for nr, nc in dirs:
                total += dfs(nr + r,nc + c)
    
            return total 

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and (r,c) not in visited:
                    area = dfs(r,c)
                    ret = max(ret, area)

        return ret