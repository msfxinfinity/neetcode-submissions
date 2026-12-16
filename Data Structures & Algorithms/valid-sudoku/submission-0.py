class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        n = len(board)
        rows = [set() for i in range(9)]
        cols = [set() for i in range(9)]
        boxes = [set() for i in range(9)]

        for i in range(n):
            for j in range(n):

                box_idx = (i//3)*3 + (j//3)

                if board[i][j] == ".":
                    continue

                elif board[i][j] in rows[i]:
                    return False
                
                elif board[i][j] in cols[j]:
                    return False

                elif board[i][j] in boxes[box_idx]:
                    return False
                
                
                rows[i].add(board[i][j])
                cols[j].add(board[i][j])
                boxes[box_idx].add(board[i][j])

        return True