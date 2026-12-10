class NumMatrix:
    def __init__(self, matrix: list[list[int]]):
        rows = len(matrix)
        cols = len(matrix[0]) if rows else 0

        self.prefix = [[0] * (cols + 1) for _ in range(rows + 1)]

        for row in range(rows):
            row_sum = 0

            for col in range(cols):
                row_sum += matrix[row][col]
                self.prefix[row + 1][col + 1] = (
                    self.prefix[row][col + 1] + row_sum
                )

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        bottom = row2 + 1
        right = col2 + 1

        return (
            self.prefix[bottom][right]
            - self.prefix[row1][right]
            - self.prefix[bottom][col1]
            + self.prefix[row1][col1]
        )