class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        path = 1
        rows, cols = len(grid), len(grid[0])
        visited = set()

        dirs = [
            (1, 0),   # Down
            (-1, 0),  # Up
            (0, 1),   # Right
            (0, -1),  # Left
            (1, 1),   # Bottom-right
            (1, -1),  # Bottom-left
            (-1, 1),  # Top-right
            (-1, -1)  # Top-left
        ]

        if grid[0][0] == 1 or grid[rows-1][cols - 1] == 1:
            return -1

        if grid[0][0] == 0 and rows == 1 and cols == 1:
            return 1

        q = deque()
        q.append((0,0))
        visited.add((0,0))

        while q:
            qLen = len(q)
            for _ in range(qLen):
                curr = q.popleft()
                
                if curr[0] == rows - 1 and curr[1] == cols - 1:
                    return path
                for nr, nc in dirs:
                    dr, dc = nr + curr[0], nc + curr[1]
                    
                    if dr < 0 or dr >= rows or dc < 0 or dc >= cols or (dr,dc) in visited or grid[dr][dc] == 1:
                        continue
                    visited.add((dr, dc))
                    q.append((dr,dc))
            path += 1

            
        return -1
