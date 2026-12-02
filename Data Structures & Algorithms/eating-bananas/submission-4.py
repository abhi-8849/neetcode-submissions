class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)

        while l <= r:
            k = l + (r - l) // 2

            total = 0
            for pile in piles:
                total += (pile + k - 1) // k
                if total > h:
                    break
            
            if total <= h:
                best = k
                r = k - 1
            else:
                l = k + 1
            
        return best