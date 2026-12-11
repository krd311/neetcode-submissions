class Solution:
    def shortestPath(self, grid: List[List[int]]) -> int:
        q = deque([(0,0)])

        rows, cols = len(grid), len(grid[0])

        if grid[0][0] == 1 or grid[rows-1][cols-1] == 1:
            return -1

        parent = dict()

        visited = set()

        ct = 0

        while q:
            level = len(q)

            for i in range(level):
                curr = q.popleft()

                dirs = [(0,1), (1,0), (-1, 0), (0,-1)]

                if (curr[0], curr[1]) == (rows - 1, cols - 1):
                    return ct

                for dr, dc in dirs:
                    nr, nc = curr[0] + dr, curr[1] + dc

                    if nr < 0 or nr >= rows or nc < 0 or nc >= cols or grid[nr][nc] == 1 or (nr, nc) in visited:
                        continue
                    visited.add((nr,nc))
                    q.append((nr,nc))
            ct += 1
                
        return -1