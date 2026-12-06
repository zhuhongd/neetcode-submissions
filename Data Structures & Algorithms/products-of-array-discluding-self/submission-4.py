class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = []
        postfix = []   
        final = []

        #Prefix
        for i in range(len(nums)):
            temp = 1
            for numbers_till_here in range(i+1):
                temp *= nums[numbers_till_here]
            prefix.append(temp)

        #postfix
        for i in range(len(nums)):
            temp = 1
            for numbers_till_here in range(i, len(nums), 1): 
                temp *= nums[numbers_till_here]
            postfix.append(temp)

        for i in range(len(nums)):
            temp = 1
            if i == 0:
                temp *= postfix[i+1]
            elif i == len(nums) - 1:
                temp *= prefix[len(nums) - 1 -1]
            else:
                temp = prefix[i-1] * postfix[i+1]
            final.append(temp)

        return final