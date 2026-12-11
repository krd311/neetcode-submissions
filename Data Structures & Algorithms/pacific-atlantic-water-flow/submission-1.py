class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        '''
        - for corner cells, they are automatically in
        - at a cell, see if we can make it to r == 0 and r == len(rows) - 1
        '''
        rows, cols = len(heights), len(heights[0])
        dirs = [(0,1), (1,0), (-1, 0), (0, -1)]
        ret = []

        '''
        - at any given cell, eval if it can reach both pacific and atlantic
        - check 4 dirs. if at some point we can touch both, set true  
        
        '''

        def check(r,c,ocean):
            q = deque()
            q.append((r,c))
            visited = set()

            while q:
                curr = q.popleft()
                currR, currC = curr[0], curr[1]

                if ocean == "p":
                    if currR == 0 or currC == 0:
                        return True
                if ocean == "a":
                    if currR == rows - 1 or currC == cols - 1:
                        return True

                for dr, dc in dirs:
                    nr, nc = currR + dr, currC + dc
                    if nr < 0 or nr >= rows or nc < 0 or nc >= cols or (nr,nc) in visited or heights[nr][nc] > heights[currR][currC]:
                        continue
                    
                    q.append((nr,nc))
                    visited.add((nr,nc))
            return False

        for r in range(rows):
            for c in range(cols):
                if check(r,c,"p") and check(r,c,"a"):
                    ret.append([r,c])

        return ret