class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # [-4, -1, -1, 0, 1, 2]
        nums.sort()
        final = []
        for i in range(len(nums)):
            if nums[i] > 0:
                break
            if i != 0 and nums[i] == nums[i-1]:
                continue
            left = i + 1
            right = len(nums) - 1
            while left < right:
                value = nums[i] + nums[left] + nums[right]
                if value < 0:
                    left += 1
                elif value > 0:
                    right -= 1
                else:
                    if [nums[i], nums[left], nums[right]] not in final:
                        final.append([nums[i], nums[left], nums[right]])
                    left += 1
        return final