class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        total = [1] * len(nums)

        #prefix pass 
        prefix = 1
        for i in range(1, len(nums)):
            prefix *= nums[i-1]
            total[i] = prefix
        
        #[1, 1, 2, 8]
        postfix = 1
        for i in range(len(nums)-2, -1, -1):
            postfix *= nums[i+1]
            total[i] *= postfix
        return total
