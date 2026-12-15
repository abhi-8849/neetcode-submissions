from collections import defaultdict

class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        graph = defaultdict(list)
        for u,v,wt in flights:
            graph[u].append((v,wt))

        
        INF = float('inf')
        dist = [INF]*n
        dist[src] = 0

        q = deque([(src,0)])
        stops = 0

        while q and stops <= k:
            for _ in range(len(q)):
                u, cost = q.popleft()

                for v, wt in graph[u]:
                    nd = cost + wt

                    if dist[u] != INF and nd < dist[v]:
                        dist[v] = nd
                        q.append((v, nd))

            stops += 1

        return -1 if dist[dst] == INF else dist[dst]
        