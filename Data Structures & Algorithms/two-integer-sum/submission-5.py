class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        for i in range(1, len(nums)):
            for k in range(1, len(nums)):
                if nums[i] + nums[k-1] == target and i != k-1:
                    return sorted([i, k-1])