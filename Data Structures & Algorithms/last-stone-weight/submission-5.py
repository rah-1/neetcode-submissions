class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-s for s in stones]
        heapq.heapify(stones)

        while len(stones) > 1:
            heavy1 = -heapq.heappop(stones)
            heavy2 = -heapq.heappop(stones)

            if heavy1 != heavy2:
                heapq.heappush(stones, -(heavy1 - heavy2))

        if stones:
            return -stones[0]
        return 0


        