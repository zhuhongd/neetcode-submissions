class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = []
        
        count_pre = 1
        for i in nums:
            prefix.append(count_pre)
            count_pre *= i

        # prefix = [1, 1, 2, 8]
        # nums = [1, 2, 4, 6]
        # postfix = [1 for i in range(len(nums))]
        count_post = 1 # 6 -> 24 ->48
        for i in range(len(nums)-1, -1, -1):
            prefix[i] *= count_post
            count_post *= nums[i]
        
        # final = []
        # for i in range(len(nums)):
        #     value = prefix[i] * postfix[i]
        #     final.append(value)
        return prefix
            