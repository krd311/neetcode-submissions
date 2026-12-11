class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ret = dict()

        for s in strs:
            sortedStr = ''.join(sorted(s))

            if sortedStr not in ret:
                ret[sortedStr] = [s]
            else:
                ret[sortedStr].append(s)
        
        returnList = []

        for v in ret.values():
            returnList.append(v)

        return returnList
        
