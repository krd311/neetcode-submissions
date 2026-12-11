class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        lettersToStr = dict()
        ret = []

        for s in strs:
            sortedStr = "".join(sorted(s))
            
            if sortedStr not in lettersToStr:
                lettersToStr[sortedStr] = [s]
            else:
                lettersToStr[sortedStr].append(s)
        
        for k in lettersToStr:
            ret.append(lettersToStr[k])

        return ret
