class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # o(n) space opt
        curr, prev = [0] * n, [0] * n
        curr[0] = 1

        for r in range(m):
            for c in range(n):
                if r > 0 and c > 0:
                    curr[c] = prev[c] + curr[c-1]
                elif r > 0 and c == 0:
                    curr[c] = prev[c]
                elif r == 0 and c > 0:
                    curr[c] = curr[c-1]
            prev = curr
            curr = [0] *  n
        
        return prev[n-1]