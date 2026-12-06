class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxnumber = 0

        l = 0
        r = 1

        while r < len(prices):
            if prices[l] < prices[r]:
                maxnumber = max(maxnumber, prices[r] - prices[l])
            else:
                l += 1
                r = l
            r += 1
        
        return maxnumber