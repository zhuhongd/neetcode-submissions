class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total = []
        for i in range(len(nums)):
            temp = 1
            for y in range(len(nums)):
                if i != y:
                    temp *= nums[y]
            total.append(temp)

        return total