class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        INF = float('inf')
        mem = {}

        def dfs(rem):
            if rem == 0:
                return 0
            if rem < 0:
                return INF
            if rem in mem:
                return mem[rem]

            best = INF
            for c in coins:
                best = min(best, 1 + dfs(rem - c))
            mem[rem] = best
            return best

        best = dfs(amount)
        return -1 if best == INF else best