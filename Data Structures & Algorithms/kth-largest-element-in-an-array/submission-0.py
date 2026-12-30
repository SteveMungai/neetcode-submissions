class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        # Convert into negative numbers
        neg = [-i for i in nums]

        # Create a max heap (using Python's min heap)
        heapq.heapify(neg)

        # Return the kth largest element
        for i in range(k - 1):
            heapq.heappop(neg)

        return -neg[0]