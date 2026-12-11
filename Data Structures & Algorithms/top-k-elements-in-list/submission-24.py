class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqs = defaultdict(int)
        heap = []
        res = []

        # top highest -> min heap
        heapq.heapify(heap)

        for num in nums:
            freqs[num] += 1
        
        for key in freqs:

            # if the top of the heap is larger than the incoming element, 
            if len(heap) >= k:
                if heap[0][0] < freqs[key]:
                    heapq.heapreplace(heap, (freqs[key], key))
            else:
                heapq.heappush(heap, (freqs[key], key))

        for freq, val in heap:
            res.append(val)

        return res
