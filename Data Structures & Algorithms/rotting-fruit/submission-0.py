class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        freshCount = 0
        visited = set()
        dirs = ((0,1), (0, -1), (1,0), (-1,0))
        mins = 0

        rows, cols = len(grid), len(grid[0])
        q = deque()

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    freshCount += 1
                if grid[r][c] == 2:
                    q.append((r,c))

        while q:
            qLen = len(q)
            snapshot = freshCount
            for _ in range(qLen):
                r,c = q.popleft()

                for nr, nc in dirs:
                    dr = nr + r
                    dc = nc + c

                    if dr < 0 or dr >= rows or dc < 0 or dc >= cols or grid[dr][dc] != 1 or (dr,dc) in visited:
                        continue
                    visited.add((dr,dc))
                    if grid[dr][dc] == 1:
                        grid[dr][dc] = 2
                        q.append((dr,dc))
                        freshCount -= 1
            if snapshot != freshCount:
                mins += 1
        if freshCount > 0:
            return -1
        return mins