class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        R,C = len(matrix), len(matrix[0])
        DIRS = {(0,1), (0,-1), (1,0), (-1,0)}
        dp = { } # (r,c):v

        def dfs(r,c,pV) -> int:
            if (r<0 or r>=R or
                c<0 or c>=C or
                matrix[r][c] <= pV):

                return 0

            if (r,c) in dp:
                return dp[(r,c)]

            res = 1
            for dr,dc in DIRS:
                res = max(res, 1 + dfs(r+dr, c+dc, matrix[r][c]))

            dp[(r,c)] = res
            return res

        for r in range(R):
            for c in range(C):
                dfs(r,c,-1)

        return max(dp.values())
        