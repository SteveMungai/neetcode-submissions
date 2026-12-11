class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k  
        self.heap = []  # min-heap holding the k largest values
        for num in nums:  # reuse add() to load the starting numbers
            self.add(num)

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)  # insert the new value
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)    # remove the smallest
        return self.heap[0]             # smallest of the top k = kth largest