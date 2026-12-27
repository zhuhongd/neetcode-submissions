class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        max_nums = 0
        # seen = set()
        for i in nums_set:
            if i - 1 not in nums_set:
                count = 1
                j = i
                while j + 1 in nums_set:
                    # seen.add(j+1)
                    count += 1
                    j += 1
                max_nums = max(max_nums, count)
        return max_nums
    # = [2,20,4,10,3,4,5]
    # [2, 3, 4, 5, 10 ,20]