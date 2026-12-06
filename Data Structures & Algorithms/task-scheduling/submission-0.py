import heapq
from collections import Counter, deque

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)
        heap = [-v for v in count.values()]
        heapq.heapify(heap)

        t = 0
        q = deque()

        while heap or q:
            t += 1

            if heap:
                cnt = heapq.heappop(heap) + 1
                if cnt:
                    q.append((cnt, t + n))
                
            if q and q[0][1] == t:
                heapq.heappush(heap, q.popleft()[0])

        return t
        