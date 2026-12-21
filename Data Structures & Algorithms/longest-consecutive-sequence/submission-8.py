class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        
        final_count = 0
        
        for i in nums:
            if i - 1 not in nums_set:
                temp_count = 1
                while i + temp_count in nums_set:
                    temp_count += 1
                final_count = max(temp_count, final_count)

        return final_count