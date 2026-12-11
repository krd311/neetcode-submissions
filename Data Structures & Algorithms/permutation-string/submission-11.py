class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l = 0
        need = Counter(s1)
        window = ""
        for r in range(len(s2)):
            window += s2[r]

            if r - l + 1 > len(s1):
                window = window[1:]
                l += 1
            if r - l + 1 == len(s1):
                if Counter(window) == need:
                    return True
            print(window)

            
        
        return False