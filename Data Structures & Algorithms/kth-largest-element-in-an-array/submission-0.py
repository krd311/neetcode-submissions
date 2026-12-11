class Solution(object):
    def findKthLargest(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        ret = []
        h = heapq.heapify(ret)

        for num in nums:
            if len(ret) == k:
                if num > ret[0]:
                    heapq.heapreplace(ret, num)
            else:
                heapq.heappush(ret, num)
        
        return ret[0]