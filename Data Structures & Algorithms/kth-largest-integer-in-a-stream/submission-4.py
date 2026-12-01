class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.heapy = nums
        self.k = k

        heapq.heapify(self.heapy)
        while len(self.heapy) > k:
            heapq.heappop(self.heapy)
        

    def add(self, val: int) -> int:
        heapq.heappush(self.heapy, val)
        if len(self.heapy) >self.k:
            heapq.heappop(self.heapy)
        return self.heapy[0]
        
