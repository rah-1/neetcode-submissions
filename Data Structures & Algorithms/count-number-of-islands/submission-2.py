class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        visited = set()
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        islands = 0

        def dfs(r, c):
            visited.add((r,c))
            for xdir, ydir in directions:
                if r+xdir >= 0 and r+xdir < len(grid) and c+ydir >= 0 and c+ydir < len(grid[0]) and grid[r+xdir][c+ydir] == "1" and (r+xdir, c+ydir) not in visited:
                    dfs(r+xdir, c+ydir)


        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "1" and (r, c) not in visited:
                    islands += 1
                    dfs(r, c)

        return islands
        

        