class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        '''
        - loop through board, find the first letter, run backtracking to see if we eventually finish a word
        - backtrack at index i, compare to word[i]
        - if match, continue
        - if not, backtrack
        ["A","B","C","E"],
        ["S","F","C","S"],
        ["A","D","E","E"]

        ["A","B","C","D"],
        ["S","A","A","T"],
        ["A","C","A","E"]

        ["a","a","a","a"],
        ["a","a","a","a"],
        ["a","a","a","a"]
        '''

        rows, cols = len(board), len(board[0])
        visited = set()

        def backtrack(r,c,i, curr):
            if i == len(word):
                return True
            
            if r < 0 or r >= rows or c < 0 or c >= cols or (r,c) in visited or board[r][c] != word[i]:
                return False

            visited.add((r,c))

            res = backtrack(r + 1, c, i + 1, curr + board[r][c]) or backtrack(r - 1, c, i + 1, curr + board[r][c]) or backtrack(r, c - 1, i + 1, curr + board[r][c]) or backtrack(r, c + 1, i + 1, curr + board[r][c])

            visited.remove((r,c))
            return res
            
        finished = False
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == word[0]:
                    if backtrack(r,c,0,board[r][c]):
                        finished = True
                        break

        return finished
