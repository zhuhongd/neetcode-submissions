class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        r = 0
        count = 0
        counter = 0
        while r != len(nums):
            if nums[r] == 1:
                counter += 1
                count = max(counter, count)
            else:
                counter = 0
            r += 1
        return count