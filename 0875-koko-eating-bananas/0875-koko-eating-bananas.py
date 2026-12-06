class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        left = 1
        right = max(piles)
        res = 0
        while left <= right:
            mid = left + (right - left)//2
            count = 0
            for i in piles:
                count += math.ceil(i/mid)# (i + mid -1)//2
            if count <= h:
                res = mid
                right = mid - 1
            else:
                left = mid + 1
        return res

