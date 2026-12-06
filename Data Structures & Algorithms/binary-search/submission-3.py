class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1

        # nums = [-1,0,2,4,6,8]
        while l <= r:
            mid = l + (r - l)//2   #i made a mistake getting the mid last time
            if target > nums[mid]:
                l = mid + 1
            elif target < nums[mid]:
                r = mid - 1
            else:
                return mid
        return -1
            
