class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # create max heap to store k closest points
        maxHeap = []

        for x,y in points:
            dist = -(x ** 2 + y ** 2)
            heapq.heappush(maxHeap, [dist, x, y]) 
            # heap sorts based on dist first. if 2 dist are same then it check x and if x 
            # same then check y
            if len(maxHeap) > k: # more than k elems remove largest point
                heapq.heappop(maxHeap)
        
        res = []

        while maxHeap:
            dist, x, y = heapq.heappop(maxHeap)
            res.append([x,y])
        return res