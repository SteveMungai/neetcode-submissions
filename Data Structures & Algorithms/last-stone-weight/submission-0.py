class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        # Convert the stones into negative numbers
        stones = [-stone for stone in stones]

        # Build the heap
        heapq.heapify(stones)

        # Continue while at least two stones exist
        while len(stones) > 1:

            # Remove the two heaviest stones
            first = -heapq.heappop(stones)
            second = -heapq.heappop(stones)

            # If they have different weights
            if first != second:

                # Calculate the remaining weight
                difference = first - second

                # Add the remaining stone back
                heapq.heappush(stones, -difference)

        # Return the remaining stone or 0
        return -stones[0] if stones else 0