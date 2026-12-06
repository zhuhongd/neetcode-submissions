class Solution:
    def trap(self, height: List[int]) -> int:
        left_most = [0] * len(height)  #[0, 0, 0, .., 0]
        # -> #[0, 0, 2, 2, 3, 3, 3, ..., 3]
        right_most = [0] * len(height) 

        #[0, 0, 2, 2, 3, 3, 3, 3, 3, 3]
        #[3, 3, 3, 3, 3, 3, 3, 2, 1, 0]
        count_left = 0
        count_right = 0

        for i in range(len(height)):
            j = -i - 1  # -1, -2,.. 
            left_most[i] = count_left
            count_left = max(count_left, height[i])

            right_most[j] = count_right
            count_right = max(count_right, height[j])
        
        final = 0
        for i in range(len(height)):
            if min(left_most[i], right_most[i]) - height[i] > 0:
                final += min(left_most[i], right_most[i]) - height[i] 
        
        return final 