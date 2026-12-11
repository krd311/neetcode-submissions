class TrieNode:
    def __init__(self):
        self.children = {}
        self.isWord = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root

        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.isWord = True

    def wildcardHelper(self, i, curr, word):
        if i == len(word):
            return curr.isWord
        
        c = word[i]

        if c == ".":
            works = False
            for child in curr.children:
                res = self.wildcardHelper(i + 1, curr.children[child], word)
                if res:
                    return True
            return False
        if c not in curr.children:
            return False
        else:
            curr = curr.children[c]
        return self.wildcardHelper(i + 1, curr, word)



    def search(self, word: str) -> bool:
        curr = self.root
        
        return self.wildcardHelper(0, curr, word)