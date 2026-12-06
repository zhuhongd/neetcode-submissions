class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        temp_dict = {}
        for i in range(len(nums)):
            temp_dict[nums[i]] = i
        
        {3:0, 4:1, 5:2}
        for i in range(len(nums)):
            value_looking_for = target - nums[i]
            if value_looking_for in temp_dict and i != temp_dict[value_looking_for]:
            # and (temp_dict[i] != temp_dict[value_looking_for]):
                return[i, temp_dict[value_looking_for]]
