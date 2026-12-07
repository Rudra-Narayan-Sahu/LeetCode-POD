class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == ".":
                    continue
                #check the columns
                for k in range(len(board[0])):
                    if i==k:
                        continue
                    if k != i and board[i][j]==board[k][j]:
                        return False
                #check the row
                for l in range(len(board)):
                    if l==j:
                        continue
                    if l != j and board[i][j]==board[i][l]:
                        return False

                #check the 3X3 Matrix it self
                box_row = (i // 3) * 3
                box_col = (j // 3) * 3
                for r in range(box_row, box_row + 3):
                    for c in range(box_col, box_col + 3):
                        if (r != i or c != j) and board[r][c] == board[i][j]:
                            return False
        return True
