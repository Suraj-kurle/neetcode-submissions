class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mprofit = 0
        
        for i in range(len(prices)):
            for j in range(i+1, len(prices)):
                profit = prices[j] - prices[i]
                mprofit = max(mprofit, profit)
        return mprofit

