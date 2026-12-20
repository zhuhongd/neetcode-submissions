class NumArray:

    def __init__(self, nums: List[int]):
        self.prefix = []
        value_so_far = 0
        for each_num in nums:
            value_so_far += each_num
            self.prefix.append(value_so_far)

        #[-2,-2,1,-4,-2,-3]


    def sumRange(self, left: int, right: int) -> int:
        till_right_value = self.prefix[right]
        if left == 0:
            till_left_value = 0
        else:
            till_left_value = self.prefix[left-1]
        
        return till_right_value - till_left_value


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)