class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-s for s in stones]
        heapq.heapify(stones)

        while len(stones) > 1:
            first = heapq.heappop(stones)
            second = heapq.heappop(stones)
            if second > first: # x < y
                heapq.heappush(stones, first - second)

        stones.append(0) # in case nothing left in heap, but if something
        # is still in heap then the val will be on top since max heap
        return abs(stones[0])