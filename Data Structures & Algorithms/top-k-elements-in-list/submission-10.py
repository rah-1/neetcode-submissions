class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        mheap = [] # min heap with k largest elements at a time (frq, val)
        frq_map = defaultdict(int) # maps val -> frq

        for n in nums:
            frq_map[n] += 1

        for ke, v in frq_map.items():
            if len(mheap) < k:
                heapq.heappush(mheap, (v, ke))
            else:
                heapq.heappush(mheap, (v, ke))
                heapq.heappop(mheap)

        res = []
        while mheap:
            res.append(heapq.heappop(mheap)[1])

        return res
        