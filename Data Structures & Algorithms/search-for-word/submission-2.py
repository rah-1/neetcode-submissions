class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]

        def dfs(r, c, seen, i):

            if i == len(word):
                return True

            for xd, yd in directions:
                xr = r + xd
                yr = c + yd

                if 0 <= xr < len(board) and 0 <= yr < len(board[0]) and board[xr][yr] == word[i:i+1] and (xr, yr) not in seen:
                    seen.add((xr, yr))
                    if dfs(xr, yr, seen, i+1):
                        return True
                    seen.remove((xr, yr))

        for r in range(len(board)):
            for c in range(len(board[0])):
                if board[r][c] == word[0:1]:
                    seen = {(r, c)}
                    if dfs(r, c, seen, 1):
                        return True

        return False


        