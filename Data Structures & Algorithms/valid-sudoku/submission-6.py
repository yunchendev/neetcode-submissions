class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # check rows
        
        for row in range(len(board)):
            seen = set()
            for i in range(len(board)):
                if board[row][i] == '.':
                    continue
                if board[row][i] in seen:
                    return False
                seen.add(board[row][i])
                        
        # check columns
 
        for col in range(len(board)):
            seen = set()
            for i in range(len(board)):
                if board[i][col] == '.':
                    continue
                if board[i][col] in seen:
                    return False
                seen.add(board[i][col])        

        # check squares

        for sub_row in range(0, 9, 3):
            for sub_col in range(0, 9, 3):
                seen = set()
                for i in range(3):
                    for j in range(3):
                        value = board[sub_row + i][sub_col + j]

                        if value == ".":
                            continue
                        if value in seen:
                            return False
                        seen.add(value)

        return True


