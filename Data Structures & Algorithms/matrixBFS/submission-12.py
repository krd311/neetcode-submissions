class Solution:
    def shortestPath(self, grid: List[List[int]]) -> int:
        ret = 0

        q = deque([(0,0)])

        rows, cols = len(grid), len(grid[0])

        if grid[0][0] == 1 or grid[rows-1][cols-1] == 1:
            return -1

        parent = dict()

        visited = set()

        while q:
            curr = q.popleft()

            dirs = [(0,1), (1,0), (-1, 0), (0,-1)]

            if (curr[0], curr[1]) == (rows - 1, cols - 1):
                temp = (rows -1, cols - 1)
                ct = 0
                while temp != (0,0):
                    temp = parent[temp]
                    ct += 1

                return ct

            for dr, dc in dirs:
                nr, nc = curr[0] + dr, curr[1] + dc

                if nr < 0 or nr >= rows or nc < 0 or nc >= cols or grid[nr][nc] == 1 or (nr, nc) in visited:
                    continue
                visited.add((nr,nc))
                parent[(nr,nc)] = (curr[0], curr[1])
                q.append((nr,nc))
        return -1