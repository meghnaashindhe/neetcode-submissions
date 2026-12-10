class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        rows = [set() for _ in range(9)]
        columns = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        for row in range(9):
            for col in range(9):
                digit = board[row][col]

                if digit == ".":
                    continue

                box = (row // 3) * 3 + (col // 3)

                if digit in rows[row] or digit in columns[col] or digit in boxes[box]:
                    return False

                rows[row].add(digit)
                columns[col].add(digit)
                boxes[box].add(digit)

        return True