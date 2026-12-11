class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        ret = float("inf")
        window = []
        l = 0

        if k == len(blocks):
            counts = Counter(blocks)
            return counts["W"]

        for r in range(len(blocks)):
            print(window, (r - l) + 1 )          
            window.append(blocks[r])
            counts = Counter(window)
            if (r - l) + 1== k:
                whiteCount = counts["W"]
                ret = min(ret, whiteCount)
                window = window[1:]
                l += 1  
            
        return ret 