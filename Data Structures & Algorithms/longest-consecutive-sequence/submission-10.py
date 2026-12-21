class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        longest = 0
        for i in nums:
            if i - 1 not in nums_set:
                temp = 1
                value = i
                # nums_set.remove(i)
                while value + 1 in nums_set:
                    temp += 1
                    value += 1
                longest = max(longest, temp)
        
        return longest