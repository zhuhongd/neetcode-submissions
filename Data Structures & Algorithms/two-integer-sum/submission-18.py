class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        temp_dict = {}
        for i, y in enumerate(nums):
            value_looking_for = target - y
            if value_looking_for in temp_dict:
                return [temp_dict[value_looking_for], i]
            temp_dict[y] = i
        return
     