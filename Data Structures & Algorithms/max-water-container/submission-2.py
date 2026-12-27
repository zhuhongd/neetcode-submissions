class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # (j - i) * min(heights[i], heights[j])
        l, r = 0, len(heights) - 1
        final_area = 0
        while l < r:
            area = (r - l) * min(heights[l], heights[r])
            final_area = max(area, final_area)
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        
        return final_area