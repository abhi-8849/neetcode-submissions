class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        ans = []
        board = ['.' * n for _ in range(n)]

        def is_safe(row, col):
            # Vertical check (same column, rows above)
            for i in range(row):
                if board[i][col] == 'Q':
                    return False

            # Left diagonal check (up and to the left)
            i, j = row - 1, col - 1
            while i >= 0 and j >= 0:
                if board[i][j] == 'Q':
                    return False
                i -= 1
                j -= 1

            # Right diagonal check (up and to the right)
            i, j = row - 1, col + 1
            while i >= 0 and j < n:
                if board[i][j] == 'Q':
                    return False
                i -= 1
                j += 1

            return True

        def solve(row):
            if row == n:
                ans.append(list(board))          # copy: board keeps changing
                return

            for col in range(n):
                if is_safe(row, col):
                    board[row] = board[row][:col] + 'Q' + board[row][col + 1:]   # place
                    solve(row + 1)
                    board[row] = board[row][:col] + '.' + board[row][col + 1:]   # remove

        solve(0)
        return ans