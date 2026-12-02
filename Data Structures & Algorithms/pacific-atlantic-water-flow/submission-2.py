class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        

        pacific = set()
        atlantic = set()
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        

        def dfs(r, c, visited):
            visited.add((r, c))

            for xd, yd in directions:
                xr = r + xd
                yr = c + yd
                
                if 0 <= xr < len(heights) and 0 <= yr < len(heights[0]) and heights[xr][yr] >= heights[r][c] and (xr, yr) not in visited:
                    dfs(xr, yr, visited)


        for i in range(len(heights)):
            dfs(i, 0, pacific)
            dfs(i, len(heights[0]) - 1, atlantic)

        for i in range(len(heights[0])):
            dfs(0, i, pacific)
            dfs(len(heights) - 1, i, atlantic)

        return [list(cell) for cell in pacific & atlantic]