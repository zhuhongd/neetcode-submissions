class Solution:
    def rob(self, nums: List[int]) -> int:
        
        # nums = [2,9,8,3,6]
                #[16,15,14,3,6]
        if len(nums) == 1:
            return nums[0]
        if len(nums) == 2:
            return max(nums[0], nums[1])

        dp = [max(nums[-2], nums[-1]), nums[-1]]

        for i in range(len(nums)-3, -1, -1):
            temp = max(nums[i]+ dp[1], dp[0])
            dp[1] = dp[0]
            dp[0] = temp
        
        return max(dp[0], dp[1])