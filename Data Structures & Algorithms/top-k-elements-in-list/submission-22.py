class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # go through each integer and keep a count of each
        # in a dict
        # use list slicing

        freqTracker = {}
        tupleList = []

        for i in nums:
            if i not in freqTracker:
                freqTracker[i] = 1
            else:
                freqTracker[i] += 1
        
        for i in freqTracker:
            tupleList.append((i,freqTracker[i]))
        
        tupleList.sort(key = lambda x: x[1], reverse=True)
        ret = []

        print(tupleList)
        for tup in tupleList:
            ret.append(tup[0])
        print(ret)
        print(ret[:k-1])
        return ret[:k]

