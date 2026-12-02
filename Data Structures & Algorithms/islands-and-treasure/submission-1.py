class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]
        inf = 2147483647
        treasure = deque()

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 0:
                    treasure.append((r,c))

        while treasure:
            row, col = treasure.popleft()
            for xd, yd in directions:
                xr = row + xd
                yr = col + yd
                if 0 <= xr < len(grid) and 0 <= yr < len(grid[0]) and grid[xr][yr] == inf:
                    treasure.append((xr, yr))
                    grid[xr][yr] = grid[row][col] + 1



            


        