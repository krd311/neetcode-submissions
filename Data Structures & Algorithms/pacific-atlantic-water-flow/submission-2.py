class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        '''
        - for corner cells, they are automatically in
        - at a cell, see if we can make it to r == 0 and r == len(rows) - 1
        '''
        rows, cols = len(heights), len(heights[0])
        dirs = [(0,1), (1,0), (-1, 0), (0, -1)]

        '''
        - at any given cell, eval if it can reach both pacific and atlantic
        - check 4 dirs. if at some point we can touch both, set true  
        
        '''

        def check(q):
            visited = set(q)
        
            while q:
                curr = q.popleft()
                currR, currC = curr[0], curr[1]


                for dr, dc in dirs:
                    nr, nc = currR + dr, currC + dc
                    if nr < 0 or nr >= rows or nc < 0 or nc >= cols or (nr,nc) in visited or heights[nr][nc] < heights[currR][currC]:
                        continue
                    q.append((nr,nc))
                    visited.add((nr,nc))
                    
            return visited

        pq = deque()
        aq = deque()

        for r in range(rows):
            for c in range(cols):
                if r == 0 or c == 0:
                    pq.append((r,c))
                if r == rows - 1 or c == cols - 1:
                    aq.append((r,c))

        pRes = check(pq)
        aRes = check(aq)

        # return union of both
        return list(pRes & aRes)