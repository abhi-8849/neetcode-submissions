import heapq

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)

        def dist(i,j):
            return abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1])

        visited = set()
        heap = [(0,0)]
        cost = 0

        while heap and len(visited) < n:
            wt,u = heapq.heappop(heap)
            if u in visited:
                continue

            visited.add(u)
            cost += wt

            for v in range(n):
                if v not in visited:
                    heapq.heappush(heap, (dist(u,v),v))

        return cost