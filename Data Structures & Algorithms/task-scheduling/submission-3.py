class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)

        max_freq = max(counts.values())

        count_of_max_freq = 0

        for f in counts.values():
            if f == max_freq:
                count_of_max_freq += 1

        ans = (max_freq - 1) * (n + 1) + count_of_max_freq

        return max(ans, len(tasks))
        
