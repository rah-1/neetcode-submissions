class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # dp
        dp = [float("inf")] * (amount + 1)
        dp[0] = 0
        # dp[a] contains mincoins to reach amount a

        for a in range(amount + 1):
            for c in coins:
                if a + c < len(dp):
                    dp[a + c] = min(dp[a + c], dp[a] + 1)

        return dp[amount] if dp[amount] != float("inf") else -1


        