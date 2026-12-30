class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        lowestPrice = prices[0]
        maxProfit = 0

        for price in prices:
            maxProfit = max(maxProfit, price - lowestPrice)
            lowestPrice = min(lowestPrice, price)

        return maxProfit