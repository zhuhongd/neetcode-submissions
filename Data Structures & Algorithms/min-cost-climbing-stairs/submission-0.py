class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # cost = [1,200,1,200,1,1,1]
        if len(cost) == 1:
            return cost[0]

        if len(cost) == 2:
            return min(cost[0], cost[1])
        
        # dp[0] is the one step, dp[1] is the second step
        dp = [cost[-2], cost[-1]]

        for i in range(len(cost) - 3, -1, -1):
            temp = min(cost[i] + dp[0], cost[i] + dp[1])
            dp[1] = dp[0]
            dp[0] = temp
        
        return min(dp[0], dp[1])