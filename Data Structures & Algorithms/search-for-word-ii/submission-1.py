class TrieNode:
    def __init__(self):
        self.children = {}
        self.isWord = False
        self.word = ""

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        curr = self.root

        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.word = word
        curr.isWord = True

    def search(self, word: str, i, j) -> bool:
        curr = self.root

        for c in word:
            if c not in curr.children:
                return False
            else:
                curr = curr.children[c]
        return curr.isWord

    def startsWith(self, prefix: str) -> bool:
        curr = self.root

        for c in prefix:
            if c not in curr.children:
                return False
            else:
                curr = curr.children[c]
        return True

    def printTrie(self):
        def dfs(node, indent=""):
            for char, child in node.children.items():
                marker = " (word)" if child.isWord else ""
                print(f"{indent}└── {char}{marker}")
                dfs(child, indent + "    ")

        print("root")
        dfs(self.root)
        

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        starts = set()
        tree = PrefixTree()
        ret = []

        for word in words:
            tree.insert(word)

        rows, cols = len(board), len(board[0])

        visited = set()

        '''
        [["o","a","a","n"],
        ["e","t","a","e"],
        ["i","h","k","r"],
        ["i","f","l","v"]]
        '''

        def dfs(i,j, node):
            if i < 0 or i >= rows or j < 0 or j >= cols or (i,j) in visited:
                return

            curr = node
            visited.add((i,j))

            if curr.isWord:
                if curr.word not in ret:
                    ret.append(curr.word)

            dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]

            for dr, dc in dirs:
                nr, nc = i + dr, j + dc
                if nr < 0 or nc < 0 or nr >= rows or nc >= cols or board[nr][nc] not in curr.children:
                    continue
                dfs(nr,nc, curr.children[board[nr][nc]])

            visited.remove((i,j))



        for i in range(rows):
            for j in range(cols):
                if tree.startsWith(board[i][j]) and board[i][j] in tree.root.children:
                    dfs(i,j, tree.root.children[board[i][j]])
    
        return ret