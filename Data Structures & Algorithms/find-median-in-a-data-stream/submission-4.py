class MedianFinder:

    def __init__(self):
        self.bigheap = []  # min heap
        self.smallheap = []  # max heap

    def addNum(self, num: int) -> None:
        smalltop = -self.smallheap[0] if self.smallheap else None
        bigtop = self.bigheap[0] if self.bigheap else None

        if smalltop is None and bigtop is None:
            heapq.heappush(self.smallheap, -num)
        else:
            if num < smalltop:
                heapq.heappush(self.smallheap, -num)
            else:
                heapq.heappush(self.bigheap, num)

        # balancing
        if len(self.smallheap) - len(self.bigheap) > 1:
            pop = heapq.heappop(self.smallheap)
            heapq.heappush(self.bigheap, -pop)
        elif len(self.bigheap) - len(self.smallheap) > 1:
            pop = heapq.heappop(self.bigheap)
            heapq.heappush(self.smallheap, -pop)

    def findMedian(self) -> float:
        if len(self.bigheap) == len(self.smallheap):
            return (self.bigheap[0] + -self.smallheap[0]) / 2
        elif len(self.bigheap) > len(self.smallheap):
            return self.bigheap[0]
        else:
            return -self.smallheap[0]