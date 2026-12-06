class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #check if row is valid
        
        column_hashmap = {}

        for row in range(len(board)):
            row_set = set()  #check if there is duplicate in the same row
            # 0
            for column in range(len(board)):
                # 1234567
                # columns detects
                if board[row][column].isdigit():
                    if column not in column_hashmap:
                        column_hashmap[column] = set()
                    if board[row][column] in column_hashmap[column]:
                        return False
                    else:
                        column_hashmap[column].add(board[row][column])
                
                # row detects
                if board[row][column].isdigit():
                    if board[row][column] not in row_set:
                        row_set.add(board[row][column])
                    elif board[row][column] in row_set:
                        return False
        
        square_set = {}
        for i in range(9):
            for j in range(9):
                temp_key = (i//3, j//3)
                if temp_key not in square_set:
                    square_set[temp_key] = []
                if board[i][j].isdigit():
                    if board[i][j] in square_set[temp_key]:
                        return False
                    else:
                        square_set[temp_key].append(board[i][j])
        
        return True

            # row: {0: [1, 2, 3], }
            # [0][0], [0][1],[0][2],
            # [1][0], [1][1], [1][2]
            # column:
            # [0][0], [1][0], [2][0],
            # [0][1], [1][1], [2][1]