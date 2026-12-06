class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1

        # [3,4,5,6,1,2], target =  4
        # [5,6,7,1,2,3,4]
        while l <= r:
            mid = (r + l) // 2
            if nums[mid] == target:
                return mid
            # if mid in left sorted array
            elif nums[mid] >= nums[l]:
                if target < nums[mid] and target >= nums[l]:
                    r = mid - 1
                else:
                    l = mid + 1
            # if mid in right sorted array
            else:
                if target > nums[mid] and target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid - 1


        # nums=[3,4,5,6,1,2]
        # target=1

        return -1