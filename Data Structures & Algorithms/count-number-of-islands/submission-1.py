class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # traverse through graph until we find a 1
        # do some bfs on that cell r, c 
        # save visited cells to handle repreat islands
        # have some sort of island counter that is increased when we 
        # find an island but have not yet visited that cell

        '''
        grid=[["1","1","0","0","1"],
              ["1","1","0","0","1"],
              ["0","0","1","0","0"],
              ["0","0","0","1","1"]]


        '''

        visited = set()

        count = 0

        '''
                def bfs(r,c):
                    # check bounds  
                    if r >= len(grid) or c >= len(grid[0]) or r < 0 or c < 0:
                        return
                    if (r,c) in visited:
                        return
                    if grid[r][c] != "1":
                        return
                    
                    # visit the cell
                    visited.add((r,c))


                    # visit neighbors
                    bfs(r - 1, c)
                    bfs(r + 1, c)
                    bfs(r, c + 1)
                    bfs(r, c - 1)
        '''

        def bfs(r,c):
            q = deque([(r,c)])
            visited.add((r,c))

            while q:
                row,col = q.popleft()

                for r,c in [(1,0), (-1,0),(0,1), (0,-1)]:
                    newRow, newCol = row + r, col + c

                    if newRow < 0 or newCol < 0 or newRow >= len(grid) or newCol >= len(grid[0]):
                        continue
                    if (newRow, newCol) in visited:
                        continue
                    if not grid[newRow][newCol] == "1":
                        continue
                    visited.add((newRow, newCol))
                    q.append((newRow,newCol))

            

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "1" and (r,c) not in visited:
                    count += 1
                    bfs(r,c)
        
        return count