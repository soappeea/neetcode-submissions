class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # use max-heap
        stones = [-s for s in stones] # negate for max
        heapq.heapify(stones)
        while len(stones) > 1:
            stone1 = heapq.heappop(stones)
            stone2 = heapq.heappop(stones)
            if stone1 == stone2: 
                continue
            heapq.heappush(stones, stone1 - stone2)
        
        if len(stones) == 1:
            return -stones[0]
        
        return 0
