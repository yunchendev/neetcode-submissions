class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        res = r # start with the largest number of bananas per hour

        while l <= r:
            k = (l + r) // 2

            hours = 0

            for pile in piles:
                hours += math.ceil(pile / k)

            if hours <= h:
                # koko is able to eat all bananas
                res = k
                # try a smaller time
                r = k - 1
            else:
                l = k + 1
                # try a faster time
        
        return res
