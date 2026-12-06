class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        final_count = 0

        # if len(nums) == 0:
            # return 0

        for i in nums_set:
            temp_counter = 1
            location = i
            if i-1 not in nums_set:
                while location+1 in nums_set:
                    temp_counter += 1
                    location += 1
            if temp_counter > final_count:
                final_count = temp_counter
            
        return final_count