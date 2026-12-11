class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l = 0

        for r in range(len(s1)- 1, len(s2)):
            s1Dict = defaultdict(int)
            s2Dict = defaultdict(int)

            for c in s1:
                s1Dict[c] += 1
            
            for c in s2[l:r + 1]:
                s2Dict[c] += 1

            print(r - l + 1)
            if s1Dict == s2Dict:
                return True
            l += 1

        return False
