class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows, cols = len(grid), len(grid[0])

        INF = 2147483647

        treasure = list()

        dirs = [(0,1), (1,0), (-1, 0), (0, -1)]

        q = deque()
        

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    q.append((r,c))

        if not q:
            return 

        '''
        - add all land to q
        - for reach land cell, find the nearest teasure using bfs
        [[2147483647,-1,0,1],
        [2147483647,2147483647,1,-1],
        [1,-1,2147483647,-1],
        [0,-1,2147483647,2147483647]]
        '''
        ct = 0
        visited = set()

        while q:
            qLen = len(q)
            for _ in range(qLen):
                curr = q.popleft()
                r, c = curr[0], curr[1]

                if grid[r][c] != -1:
                    if ct < grid[r][c]:
                        grid[r][c] = ct

                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc

                    if nr < 0 or nr >= rows or nc < 0 or nc >= cols or grid[nr][nc] == -1 or (nr,nc) in visited:
                        continue
                    visited.add((nr,nc))
                    q.append((nr,nc))
            ct += 1



    
        