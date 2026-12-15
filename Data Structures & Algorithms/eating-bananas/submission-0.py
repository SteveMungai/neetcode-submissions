class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # Search over speeds: slowest possible is 1, fastest we'd ever need is the biggest pile
        low = 1
        high = max(piles)

        # Best answer found so far 
        result = high

        while low <= high:
            # Middle speed to test 
            k = low + (high - low) // 2

            # Total hours needed at speed k: ceil(pile / k) for every pile
            hours = 0
            for p in piles:
                hours += math.ceil(p / k)

            if hours <= h:
                # k works, so record it and try a slower speed
                result = k
                high = k - 1
            else:
                # k is too slow, so try a faster speed
                low = k + 1

        return result