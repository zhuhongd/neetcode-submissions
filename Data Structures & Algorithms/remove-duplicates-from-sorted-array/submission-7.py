class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        pointer1 = 1
        for i in range(1, len(nums)):
            if nums[i] != nums[i-1]:
                nums[pointer1] = nums[i]
                pointer1 += 1
        return pointer1