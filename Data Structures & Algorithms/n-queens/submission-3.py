class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []
        board = [['.']*n for _ in range(n)]

        cols = set()
        diag = set()
        anti = set()

        def dfs(r: int) -> None:
            if r == n:
                res.append(["".join(row) for row in board])
                return

            for c in range(n):
                if c in cols or (r-c) in diag or (r+c) in anti:
                    continue

                cols.add(c)
                diag.add(r-c)
                anti.add(r+c)
                board[r][c] = 'Q'

                dfs(r+1)
                
                cols.remove(c)
                diag.remove(r-c)
                anti.remove(r+c)
                board[r][c] ='.'

        dfs(0)
        return res