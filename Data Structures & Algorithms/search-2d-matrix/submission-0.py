class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l = 0
        r = len(matrix) - 1
   
        # first loop to find the correct matrix
        while l <= r:
            mid = (l + r) // 2
            if target > matrix[mid][-1]:
                l = mid + 1
            elif target < matrix[mid][0]:
                r = mid - 1
            else:
                break

        # second binary search to find the number
        # l1 = 0
        # r1 = len(matrix[mid]) - 1

        # while l1 <= r1:
        #     midmid = (l1 + r1) // 2
        #     if target > matrix[mid][midmid]:
        #         l = midmid + 1
        #     elif target < matrix[mid][midmid]:
        #         r = midmid - 1
        #     else:
        #         return True
        for i in matrix[mid]:
            if i == target:
                return True
        return False
