class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = defaultdict(int)

        for task in tasks:
            counts[task] -= 1

        heapy = list(counts.values())
        heapq.heapify(heapy)

        queue = deque()
        ticks = 0

        while heapy or queue:
            ticks += 1

            if queue and queue[0][1] == ticks:
                quantity, available = queue.popleft()
                heapq.heappush(heapy, quantity)

            if heapy:
                quantity = heapq.heappop(heapy)
                quantity += 1

                if quantity < 0:
                    queue.append((quantity, ticks + n + 1))

        return ticks