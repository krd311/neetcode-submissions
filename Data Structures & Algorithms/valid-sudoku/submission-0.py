class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows, cols = len(board), len(board[0])

        '''
        - row must have 1-9 no dup
        - col must have 1-9 no dup (maybe use set to check)
        - 3x3 grid (modulo) must have 1-9 no dups (maybe set again)
        - return bool
        '''
        valid = {"1", "2", "3", "4", "5", "6", "7", "8", "9", "."}

        squareToVals = defaultdict(set)

        rowSet = set()
        colSet = set()
        for i in range(rows): 
            for j in range(cols):  
                if board[i][j] != ".":
                    if board[i][j] in colSet or board[i][j] not in valid:
                        return False
                    colSet.add(board[i][j])
                if board[j][i] != ".":
                    if board[j][i] in rowSet or board[j][i] not in valid:
                        return False
                    rowSet.add(board[j][i])

                squareRow = i // 3
                squareCol = j // 3

                if board[i][j] != "." and board[i][j] in squareToVals[(squareRow,squareCol)]:
                    return False

                squareToVals[squareRow, squareCol].add(board[i][j])
                
            rowSet = set()
            colSet = set()
        print(squareToVals)
        return True
                