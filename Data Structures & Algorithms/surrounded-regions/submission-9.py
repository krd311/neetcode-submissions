class Solution:
    def solve(self, board: List[List[str]]) -> None:
        '''
        - search grid for an 0
        - if we find one, traverse it to get a collection of the cells in that region
        - for the region, if no cells touch the border, then it now must become made of X

        ["O","X","X","O","X"],
        ["X","X","X","X","O"],
        ["X","X","X","X","X"],
        ["O","X","X","X","O"],
        ["X","X","O","X","O"]

        ["O","X","X","O","X"],
        ["X","X","X","X","O"],
        ["X","X","X","O","X"],
        ["O","X","O","O","O"],
        ["X","X","O","X","O"]
        '''

        rows, cols = len(board), len(board[0])

        regions = defaultdict(list)
        visited = set()
        dirs = [(0,1), (1,0), (0,-1), (-1,0)]

        def dfs(r,c):
            if r < 0 or r >= rows or c < 0 or c >= cols or (r,c) in visited or board[r][c] != "O":
                return
                
            visited.add((r,c))
            board[r][c] = "#"

            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                dfs(nr,nc)

        for r in range(rows):
            for c in range(cols):
                if (r == 0 or c == 0 or r == rows - 1 or c == cols - 1) and board[r][c] == "O" and (r,c) not in visited:
                    dfs(r,c)

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O":
                    board[r][c] = "X"

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "#":
                    board[r][c] = "O"



        