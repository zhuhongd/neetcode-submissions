class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maximum = 0
        for i in range(len(prices)-1):
            r = i + 1
            while r < len(prices):
                if prices[r] - prices[i] > maximum:
                    maximum = prices[r] - prices[i]    
                r += 1
        return maximum