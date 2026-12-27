class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        # prefix
        prefix_left = [0] * len(nums)
        #[0, 1, 8, 11, 17, 22, 28]
        postfix_right = [0] * len(nums)
        #[27, 20, 17, 11, 6, 0]      
        left_count, right_count = 0, 0

        for i in range(len(nums)):
            j = -i - 1

            # calculating prefix on the left
            prefix_left[i] = left_count
            left_count += nums[i]
            # calculating postfix on the right
            postfix_right[j] = right_count
            right_count += nums[j]   
          

        for i in range(len(nums)):
            if prefix_left[i] == postfix_right[i]:
                return i
        
        return -1 
