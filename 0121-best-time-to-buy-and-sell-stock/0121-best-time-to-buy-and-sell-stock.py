class Solution:
    def maxProfit(self, prices: list[int]) -> int:

        minimumprice=prices[0]
        profit=0

        for i in range(1,len(prices)):
            if prices[i] < minimumprice:
                minimumprice=prices[i]
            elif prices[i]-minimumprice > profit:
                profit=prices[i]-minimumprice
        return profit



        