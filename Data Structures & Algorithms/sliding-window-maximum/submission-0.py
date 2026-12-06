class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        l = 0
        final_list = []
        r = l + k - 1

        while r < len(nums):    
            final_list.append(max(nums[l : r+1]))
            l += 1
            r += 1
        return final_list