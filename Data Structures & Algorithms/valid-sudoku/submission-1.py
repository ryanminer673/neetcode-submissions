class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        valid = {"1", "2", "3", "4", "5", "6", "7", "8", "9", "."}
        #check 3x3s

        seen_block1 = set()
        seen_block2 = set()
        seen_block3 = set()
        seen_block4 = set()
        seen_block5 = set()
        seen_block6 = set()
        seen_block7 = set()
        seen_block8 = set()
        seen_block9 = set()

        for row in range(len(board)):
            seen_row = set()
            seen_col = set()

            for col in range(len(board[row])):

                if board[row][col] not in valid: # check all for valid cell values
                    return False
                
                # checks if ive seen this value in this row already
                if board[row][col] != ".":
                    if board[row][col] in seen_row:
                        return False
                    else:
                        seen_row.add(board[row][col])

                # checks if ive seen this value in this col already
                if board[col][row] != ".":
                    if board[col][row] in seen_col:
                        return False
                    else:
                        seen_col.add(board[col][row])

                if board[row][col] != ".":

                    # row 1
                    if row < 3 and col < 3:
                        if board[row][col] in seen_block1:
                            return False
                        else:
                            seen_block1.add(board[row][col])
                    elif row >= 3 and row < 6 and col < 3:
                        if board[row][col] in seen_block2:
                            return False
                        else:
                            seen_block2.add(board[row][col])
                    elif row >= 6 and row < 9 and col < 3:
                        if board[row][col] in seen_block3:
                            return False
                        else:
                            seen_block3.add(board[row][col])

                    # row 2
                    if row < 3 and col >= 3 and col < 6:
                        if board[row][col] in seen_block4:
                            return False
                        else:
                            seen_block4.add(board[row][col])
                    elif row >= 3 and row < 6 and col >= 3 and col < 6:
                        if board[row][col] in seen_block5:
                            return False
                        else:
                            seen_block5.add(board[row][col])
                    elif row >= 6 and row < 9 and col >= 3 and col < 6:
                        if board[row][col] in seen_block6:
                            return False
                        else:
                            seen_block6.add(board[row][col])

                    if row < 3 and col >= 6 and col < 9:
                        if board[row][col] in seen_block7:
                            return False
                        else:
                            seen_block7.add(board[row][col])
                    elif row >= 3 and row < 6 and col >= 6 and col < 9:
                        if board[row][col] in seen_block8:
                            return False
                        else:
                            seen_block8.add(board[row][col])
                    elif row >= 6 and row < 9 and col >= 6 and col < 9:
                        if board[row][col] in seen_block9:
                            return False
                        else:
                            seen_block9.add(board[row][col])
                    


        return True
                

            
