class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_set = defaultdict(set) #{0: {1, 2, ...}}, key: row, value is 
        column_set = defaultdict(set)
        nine = defaultdict(set)

        for r in range(len(board)):
            for c in range(len(board[0])):
                value = board[r][c]
                coordinate = (r//3, c//3)
                if value == ".":
                    continue
                if value in row_set[r] or value in column_set[c] or value in nine[coordinate]:
                    return False
                row_set[r].add(value)
                column_set[c].add(value)
                nine[coordinate].add(value)
        
        return True