class Solution:
    def trap(self, height: List[int]) -> int:
        # maxHeight_left = [0, 0, 2, 2, 3, 3, ...]
        # maxHeight_right = [3, 3, 3, 3, 2, 1, 0]

        maxHeight_left, maxHeight_right = [0] * len(height), [0] * len(height)
        max_l_count, max_r_count = 0, 0
        
        for left in range(len(height)):
            right = -left - 1
            
            maxHeight_left[left] = max_l_count
            maxHeight_right[right] = max_r_count

            max_l_count = max(max_l_count, height[left])
            max_r_count = max(max_r_count, height[right])
        
        final = 0
        for i in range(len(maxHeight_left)):
            final += max(0, min(maxHeight_left[i], maxHeight_right[i]) - height[i])
        return final