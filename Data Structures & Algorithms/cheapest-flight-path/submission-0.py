class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        INF = float('inf')
        dist = [INF]*n
        dist[src] = 0

        for _ in range(k+1):
            temp = dist[:]
            for u,v,wt in flights:
                if dist[u] != INF and dist[u] + wt < temp[v]:
                    temp[v] = dist[u] + wt

            dist = temp

        return -1 if dist[dst] == INF else dist[dst]        