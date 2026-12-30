class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        # Create an empty min heap
        min_heap = []

        for x, y in points:

            # Calculate squared Euclidean distance
            dist = x**2 + y**2

            # Store distance and point in heap
            heapq.heappush(min_heap, (dist, [x, y]))

        # Extract the k closest points
        result = []

        for i in range(k):
            dist, point = heapq.heappop(min_heap)
            result.append(point)

        return result