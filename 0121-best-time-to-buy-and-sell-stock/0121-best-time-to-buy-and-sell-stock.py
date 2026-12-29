class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price = float('inf')
        max_profit = 0

        for price in prices:
            profit = price - min_price
            max_profit = max(profit, max_profit)
            min_price = min(min_price, price)

        return max_profit