class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        temp = nums.copy()
        for i in temp:
            if i == val:
                nums.remove(i)
        return len(nums)