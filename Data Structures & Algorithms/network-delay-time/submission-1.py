import heapq
from collections import defaultdict

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = defaultdict(list)
        for u, v, wt in times:
            graph[u].append((v, wt))

        dist = [float('inf')] * (n + 1)
        dist[k] = 0
        heap = [(0, k)]                        # (distance so far, node)

        while heap:
            d, u = heapq.heappop(heap)
            if d > dist[u]:                    # stale entry
                continue

            for v, wt in graph[u]:
                if dist[u] + wt < dist[v]:     # going through u is cheaper
                    dist[v] = dist[u] + wt
                    heapq.heappush(heap, (dist[v], v))

        ans = max(dist[1:])
        return -1 if ans == float('inf') else ans