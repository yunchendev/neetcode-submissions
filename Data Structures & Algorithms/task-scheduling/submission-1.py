class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # if there is no contraint for n then return the length of tasks
        # the tasks can be performed without any consideration of cycles
        if n == 0:
            return len(tasks)
        # count the task of mask frequencies 

        freq = Counter(tasks)
        # always run the tasks with the largest remaining
        # use a max heap to keep track of what tasks to run
        # store values in min heap with negative

        max_heap = [-c for c in freq.values()]
        heapq.heapify(max_heap)
        time = 0

        # cooldown queue: (available_time, neg_remaining_count)
        q = deque()  # deque[tuple[int, int]]: (ready_at, neg_count)

        while max_heap or q:
            time += 1

            # if something is cooled down then make it available 
            if q and q[0][0] == time:
                _, count = q.popleft()
                heapq.heappush(max_heap, count)

            if max_heap:
                # run the most frequent available task
                count = heapq.heappop(max_heap)
                count += 1
                # increment by since it's being used

                if count < 0:
                    # if there are still tasks pending put it on the deque and process it once time reaches its cycle
                    # same task requires n cycles between 
                    q.append((time + n + 1, count))
            else:
                # if there's no values in max_heap you can jump immediately to time - 1 to process the next cycle immediately
                # no need to go through idle periods 
                time = q[0][0] - 1
        return time


