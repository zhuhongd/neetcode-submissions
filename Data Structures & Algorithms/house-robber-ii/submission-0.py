class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        if len(nums) == 2:
            return max(nums[0], nums[1])

        dp_1 = [max(nums[-1], nums[-2]), nums[-1]]

        for i in range(len(nums) - 3, -1, -1):
            temp = max(nums[i] + dp_1[1], dp_1[0])
            dp_1[1] = dp_1[0]
            dp_1[0] = temp

        # i skip the last one, to look for the optimized one in the first one
        dp_2 = [max(nums[-2], nums[-3]), nums[-2]]
        for i in range(len(nums) - 4, -1, -1):
            temp = max(nums[i] + dp_2[1], dp_2[0])
            dp_2[1] = dp_2[0]
            dp_2[0] = temp

        return max(dp_2[0], dp_1[1])