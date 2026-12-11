class Solution:
    def shortestDistance(self, wordsDict: List[str], word1: str, word2: str) -> int:
        word1Idx = -1
        word2Idx = -1

        res = float("inf")

        for i in range(len(wordsDict)):
            if wordsDict[i] == word1:
                word1Idx = i
            if wordsDict[i] == word2:
                word2Idx = i

            if word1Idx != -1 and word2Idx != -1:
                print(word2Idx,word1Idx)
                res = min(res, abs(word2Idx- word1Idx))
        return res

