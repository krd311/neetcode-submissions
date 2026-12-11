from collections import deque

class Solution:
    def getFood(self, grid: List[List[str]]) -> int:
        dirs = [(0,1), (1,0), (-1,0), (0,-1)]

        rows, cols = len(grid), len(grid[0])
        visited = set()

        def getPath(r,c):
            q = deque()
            q.append((r,c))
            visited.add((r,c))
            ct = 0
            while q:
                qLen = len(q)
                for _ in range(qLen):
                    cr, cc = q.popleft() 
                    print(cr,cc)
                    if grid[cr][cc] == "#":
                        return ct
                    
                    for dr, dc in dirs:
                        nr, nc = cr + dr, cc + dc

                        if nr < 0 or nr >= rows or nc < 0 or nc >= cols or grid[nr][nc] == "X" or (nr,nc) in visited:
                            continue
                        visited.add((nr,nc))
                        q.append((nr,nc))
                ct += 1

        for r in range(rows):
            for c in range(cols):
                # found starting point
                if grid[r][c] == "*":
                    res = getPath(r,c)
                    if not res:
                        return -1
                    else:
                        return res
