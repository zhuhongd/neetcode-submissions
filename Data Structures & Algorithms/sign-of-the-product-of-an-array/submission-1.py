class Solution:
    def arraySign(self, nums: List[int]) -> int:
        counter = 1

        for i in nums:
            counter *= i

        if counter > 0:
            return 1
        elif counter < 0:
            return -1
        else:
            return 0