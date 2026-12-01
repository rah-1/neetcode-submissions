class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
            euclid = []

            for x, y in points:
                dist = math.sqrt(math.pow(x, 2) + math.pow(y, 2))
                euclid.append((dist, [x, y]))

            heapq.heapify(euclid)

            res = []
            for i in range(k):
                dist, l = heapq.heappop(euclid)
                res.append(l)

            return res

        