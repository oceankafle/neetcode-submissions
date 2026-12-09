class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # create 3 dictionaries to track the row, col, and subsquare

        rows = defaultdict(set)
        cols = defaultdict(set)
        squares = defaultdict(set)

        for r in range(9):
            for c in range(9):
                if board[r][c] == ".":
                    continue
                # this means we hit a number and we wanna check if its in our dictionaries
                elif (board[r][c] in rows[r] or
                    board[r][c] in cols[c] or
                    board[r][c] in squares[(r//3, c//3)]):
                    return False
                else:
                    rows[r].add(board[r][c])
                    cols[c].add(board[r][c])
                    squares[(r//3, c//3)].add(board[r][c])
                 
        return True