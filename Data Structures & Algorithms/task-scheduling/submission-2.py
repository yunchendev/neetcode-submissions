class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        if n == 0:
            return len(tasks)

        freq = Counter(tasks)

        max_heap = [-c for c in freq.values()]

        heapq.heapify(max_heap)

        q = deque()
        time = 0
        while max_heap or q:
            time += 1
            if q and q[0][0] == time:
                _, count = q.popleft()
                heapq.heappush(max_heap, count)

            if max_heap:
                count = heapq.heappop(max_heap)
                count += 1

                if count < 0:
                    q.append(((time + n + 1), count))
            else:
                time = q[0][0] - 1

        return time