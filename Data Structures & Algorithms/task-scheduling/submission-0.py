class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        # Count frequency of each task
        count = Counter(tasks)

        # Build max heap using negative frequencies
        max_heap = [-freq for freq in count.values()]
        heapq.heapify(max_heap)

        # Queue stores [remaining frequency, available time]
        queue = deque()

        time = 0

        while max_heap or queue:

            time += 1

            # Release tasks whose cooldown has expired
            if queue and queue[0][1] <= time:
                heapq.heappush(max_heap, queue.popleft()[0])

            # Execute the most frequent available task
            if max_heap:
                freq = heapq.heappop(max_heap)

                # Reduce frequency (negative number moves towards zero)
                freq += 1

                # If task still has executions remaining
                if freq < 0:
                    queue.append([freq, time + n + 1])

        return time