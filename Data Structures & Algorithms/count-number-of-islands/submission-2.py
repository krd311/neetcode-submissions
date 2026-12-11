class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        visited = set()
        dirs = [(1,0), (-1, 0), (0, -1), (0,1)]

        ret = 0

        def dfs(r,c):
            
            if r < 0 or r >= rows or c < 0 or c >= cols or (r,c) in visited or grid[r][c] == "0":
                return
            
            visited.add((r,c))

            for nr, nc in dirs:
                dfs(nr + r, nc + c)
            

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r,c) not in visited:
                    dfs(r,c)
                    ret += 1
        return ret