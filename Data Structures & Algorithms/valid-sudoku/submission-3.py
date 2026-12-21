class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        columns = defaultdict(set)
        nine = defaultdict(set)

        for r in range(len(board)):
            for c in range(len(board[0])):
                value = board[r][c]
                if value == ".":
                    continue
                #check condition, if fail return false
                if value in rows[r] or value in columns[c] or value in nine[(r//3, c//3)]:
                    return False
                
                rows[r].add(value)
                columns[c].add(value)
                nine[(r//3, c//3)].add(value)
        return True
