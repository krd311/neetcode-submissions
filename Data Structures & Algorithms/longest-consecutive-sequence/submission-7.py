class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        '''
        - start at an element
        - add it to a hash set if it doesn't exist in it yet. if it does, move on
        - see if nums contains element + 1
        - if it does, add it to set
        '''

        converted = set(nums)
        #print(converted)
        res = set()
        maxSize = 0
        for i in converted:
            if i - 1 in res:
                continue
            else:
                current = i
                size = 1

                idx = 1 
                while current + idx in converted:
                    res.add(current + idx)
                    idx += 1
                    size += 1
                maxSize = max(maxSize, size)
                res = set()
                


        return maxSize
