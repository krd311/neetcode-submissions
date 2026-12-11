class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        '''
        - loop through board, find the first letter, run backtracking to see if we eventually finish a word
        - backtrack at index i, compare to word[i]
        - if match, continue
        - if not, backtrack
        [["C","A","A"],
         ["A","A","A"],
         ["B","C","D"]]
        '''

        rows, cols = len(board), len(board[0])
        dirs = [(0,1), (1,0), (0,-1), (-1,0)]
        visited = set()

        def dfs(r,c,wordInd):
            if r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] != word[wordInd] or (r,c) in visited:
                return

            if wordInd == len(word) - 1 and (word[wordInd] == board[r][c]):
                print(word[wordInd] , board[r][c], r,c)
                return True

            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                visited.add((r,c))
                res = dfs(nr,nc, wordInd + 1)
                if res:
                    return True
                visited.remove((r,c))


        for r in range(rows):
            for c in range(cols):
                if board[r][c] == word[0]:
                    res = dfs(r,c, 0)
                    if res:
                        return True
        return False