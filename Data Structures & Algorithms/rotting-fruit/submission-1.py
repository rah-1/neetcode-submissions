class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        fresh = 0
        q = deque()
        directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1:
                    fresh += 1
                elif grid[r][c] == 2:
                    q.append((r, c))

        time = 0
        while q and fresh > 0:
            time += 1
            for i in range(len(q)):
                r, c = q.popleft()

                for xd, yd in directions:
                    xr = r + xd
                    yr = c + yd

                    if 0 <= xr < len(grid) and 0 <= yr < len(grid[0]) and grid[xr][yr] == 1:
                        fresh -= 1
                        grid[xr][yr] = 2
                        q.append((xr, yr))



        return time if fresh == 0 else -1




        
        