class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        longest = 0
        for i in nums:
            if i - 1 not in nums:
                temp = 1
                value = i
                while value + 1 in nums:
                    temp += 1
                    value += 1
                longest = max(temp, longest)
            
        return longest