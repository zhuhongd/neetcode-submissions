class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        
        # if len(nums) == 1:
        #     return 1
        
        # if len(nums) == 2:
        #     if nums[0] < nums[1]:
        #         return 2
        #     else:
        #         return 1
        
        dp = [1] * len(nums)
        for i in range(1,len(nums)):
            for j in range(i):
                if nums[i] > nums[j]:
                    dp[i] = max(dp[i], dp[j] + 1)
        return max(dp)
        # print(dp)