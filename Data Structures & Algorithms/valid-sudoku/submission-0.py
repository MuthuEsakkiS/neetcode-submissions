class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        n = len(board)
        box_size = int(n ** 0.5)

        rows = [0] * n
        cols = [0] * n
        boxes = [0] * n

        for r in range(n):
            for c in range(n):
                val = board[r][c]
                if val == ".":
                    continue

                bit = 1 << (int(val) - 1)
                box_idx = (r // box_size) * box_size + (c // box_size)

                # Check if this digit's bit is already set in row, col, or box
                if (rows[r] & bit) or (cols[c] & bit) or (boxes[box_idx] & bit):
                    return False

                # Record the digit by turning on its bit
                rows[r] |= bit
                cols[c] |= bit
                boxes[box_idx] |= bit

        return True