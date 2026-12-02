class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        visited = set()
        max_size = 0
        directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]
        sz = 0

        def dfs(r, c):
            nonlocal sz
            visited.add((r, c))

            for xdir, ydir in directions:
                xres = r + xdir
                yres = c + ydir

                if 0 <= xres < len(grid) and 0 <= yres < len(grid[0]) and (xres, yres) not in visited and grid[xres][yres] == 1:
                    sz += 1
                    dfs(xres, yres)

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1 and (r, c) not in visited:
                    sz = 1
                    dfs(r, c)
                    max_size = max(max_size, sz)

        return max_size
        