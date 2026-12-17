class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        maxprofit = 0
        for i in range(len(prices)):
            if prices[i] < prices[left]:
                left = i
            else:
                profit = prices[i] - prices[left]
                maxprofit = max(maxprofit, profit)
        return maxprofit            