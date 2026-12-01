class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        board = [["."] * n for _ in range(n)]
        result = []

        visited_cols = set()
        visited_diag1 = set()
        visited_diag2 = set()

        def helper(row):
            if row == n:
                result.append(["".join(r) for r in board])
                return

            for col in range(n):
                if (col in visited_cols or
                    (row-col) in visited_diag1 or
                    (row+col) in visited_diag2):
                    continue

                board[row][col] = "Q"
                visited_cols.add(col)
                visited_diag1.add(row-col)
                visited_diag2.add(row+col)

                helper(row+1)

                board[row][col] = "."
                visited_cols.remove(col)
                visited_diag1.remove(row-col)
                visited_diag2.remove(row+col)

        helper(0)
        return result