class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # traverse the grid until we run into the first letter of the string
        # traverse up, down, left, right if applicable
        # keep a running list of the past characters, if we join the chars
        # and it equals our word, we have found it and return true

        visited = set()

        def dfs(r, c, i):
            
            if r < 0 or c < 0 or r>= len(board) or c >= len(board[0]):
                return False
            if word[i] != board[r][c] or (r,c) in visited:
                return False
            if i == len(word) - 1 and word[i] == board[r][c]:
                return True

            
            
            # mark cell as visited
            visited.add((r,c))
            # traverse the graph up down left right
            found = dfs(r + 1, c, i + 1) or dfs(r - 1, c, i + 1) or dfs(r, c + 1, i + 1) or dfs(r, c - 1, i + 1)

            visited.remove((r,c))

            return found

        for r in range(len(board)):
            for c in range(len(board[0])):
                char = board[r][c]

                # if we found the first letter of the word
                if char == word[0]:
                    if dfs(r,c,0):
                        return True
                    else:
                        continue
        return False

        