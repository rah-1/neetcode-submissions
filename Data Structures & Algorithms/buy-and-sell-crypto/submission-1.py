class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        profit = 0
        buy = 0
        sell = 1

        if len(prices) == 1:
            return 0

        while (sell < len(prices)):
            if prices[buy] < prices[sell]:
                profit = max(profit, prices[sell] - prices[buy])
                sell += 1
            else:
                buy = sell
                sell = buy + 1

        return profit
        