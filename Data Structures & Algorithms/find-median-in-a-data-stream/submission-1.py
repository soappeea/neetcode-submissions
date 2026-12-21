class MedianFinder:

    def __init__(self):
        self.leftMaxHeap = [] # contain smaller half
        self.rightMinHeap = [] # contain larger half 

    def addNum(self, num: int) -> None:
        # O(logn) time -> heap
        if self.rightMinHeap and num > self.rightMinHeap[0]:
            heapq.heappush(self.rightMinHeap, num)
        else:
            heapq.heappush(self.leftMaxHeap, -1 * num)
        
        # if size diff between 2 heaps greater than one, rebalance
        if len(self.rightMinHeap) - len(self.leftMaxHeap) > 1:
            heapq.heappush(self.leftMaxHeap, -1 * heapq.heappop(self.rightMinHeap))
        elif len(self.leftMaxHeap) - len(self.rightMinHeap) > 1:
            heapq.heappush(self.rightMinHeap, -1 * heapq.heappop(self.leftMaxHeap))

    def findMedian(self) -> float:
        # O(1) time -> left half return max and right half return min
        # if odd, median is elem from half with larger size
        
        if len(self.rightMinHeap) > len(self.leftMaxHeap):
            return self.rightMinHeap[0]
        elif len(self.leftMaxHeap) > len(self.rightMinHeap):
            return -1 * self.leftMaxHeap[0]
        
        return (-1 * self.leftMaxHeap[0] + self.rightMinHeap[0])/2.0