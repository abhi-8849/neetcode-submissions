class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        best = float('inf')
        l = 1
        r = max(piles)

        while l <= r:
            k = l + (r - l) // 2

            total = 0
            for pile in piles:
                total += pile // k
                if pile % k:
                    total += 1
            
            if total <= h:
                best = min(best, k)
                r = k - 1
            else:
                l = k + 1
            
        return best