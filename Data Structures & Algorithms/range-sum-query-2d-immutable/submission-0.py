class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.matrix = matrix


    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        count = 0
        for rows in range(row1, row2+1):
            for columns in range(col1, col2+1):
                count += self.matrix[rows][columns]
        return count

# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)

# [2,1,4,3] -> [5,0] - > [5, 6, 3, 1, 2, 0, 4, 1, 0]