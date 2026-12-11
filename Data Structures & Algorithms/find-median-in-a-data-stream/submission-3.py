class MedianFinder:

    def __init__(self):
        self.min_heap = [] # root == smallest of larger half
        self.max_heap = [] # root == largest of smaller half

    def addNum(self, num: int) -> None:
        # compare val to the top of each heap
        # but need to see which one it belongs to

        if self.max_heap and num <= -self.max_heap[0]:
            heapq.heappush(self.max_heap, -num)
        else:
            heapq.heappush(self.min_heap, num)
        
        # check balance
        if abs(len(self.min_heap) - len(self.max_heap)) > 1:
            if len(self.min_heap) > len(self.max_heap):
                # pop from min heap, add that value to max heap
                # dont forget to negative
                heapq.heappush(self.max_heap, -heapq.heappop(self.min_heap))
            else:
                heapq.heappush(self.min_heap, -heapq.heappop(self.max_heap))
        



    def findMedian(self) -> float:
        if len(self.max_heap) == len(self.min_heap):
            num1 = 0
            num2 = 0
            if self.min_heap:
                num1 = self.min_heap[0]
            if self.max_heap:
                num2 = -self.max_heap[0]
            return (num1+num2) / 2.0
        else:
            if len(self.max_heap) > len(self.min_heap):
                return -self.max_heap[0]
            if len(self.max_heap) < len(self.min_heap):
                return abs(self.min_heap[0])

        