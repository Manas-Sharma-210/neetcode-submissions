class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)
        res = 0
        while left <= right:
            mid = (left + right) // 2
            totalhours = 0
            for pile in piles:
                totalhours += (pile + mid - 1) // mid
            if totalhours <= h:
                res = mid
                right = mid - 1 
            else:
                left = mid + 1
        return res            