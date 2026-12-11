class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mprofit = 0
        buying = prices[0]
        for price in prices:
            profit = price - buying
            if price < buying:
                buying = price
            mprofit = max(mprofit, profit)
        return mprofit
            