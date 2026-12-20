class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.prefix_matrix = []
        rows, columns = len(matrix), len(matrix[0])
        for i in range(rows + 1):
            temp = []
            for j in range(columns + 1):
                temp.append(0)
            self.prefix_matrix.append(temp)
        # return prefix_matrix
        for r in range(rows):
            row_sum = 0
            for c in range(columns):
                row_sum += matrix[r][c]
                square_sum = row_sum + self.prefix_matrix[r][c+1]
                self.prefix_matrix[r+1][c+1] = square_sum

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        
        total_square = self.prefix_matrix[row2+1][col2+1]
        one_above = self.prefix_matrix[row1][col2+1]
        one_left = self.prefix_matrix[row2+1][col1]
        left_right_twice_count = self.prefix_matrix[row1][col1]

        return total_square - one_above - one_left + left_right_twice_count

# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)

# [2,1,4,3] -> [5,0] - > [5, 6, 3, 1, 2, 0, 4, 1, 0]