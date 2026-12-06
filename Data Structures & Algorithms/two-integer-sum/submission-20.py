class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_map = {}
        for i in range(len(nums)):
            value_looking_for = target - nums[i]
            if value_looking_for in hash_map:
                return [hash_map[value_looking_for], i]
            hash_map[nums[i]] = i
        return 