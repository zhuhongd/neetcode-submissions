class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxnumber = 0
        for i in range(len(heights)):
            left_mover = i + 1
            while left_mover != len(heights):
                if i == len(heights) - 1:
                    break
                if min(heights[i], heights[left_mover]) * (left_mover - i) > maxnumber:
                    maxnumber = min(heights[i], heights[left_mover]) * (left_mover - i)

                left_mover += 1

        return maxnumber