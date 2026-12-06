class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        temp_dict = {}
        for i in range(len(nums)):
            if nums[i] not in temp_dict:
                temp_dict[nums[i]] = 1
            else:
                return True
        return False
