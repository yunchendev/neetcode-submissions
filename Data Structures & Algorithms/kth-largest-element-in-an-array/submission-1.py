class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        min_heap = []

        for x in nums:
            heapq.heappush(min_heap, x)
            if len(min_heap) > k:
                heapq.heappop(min_heap)

        return min_heap[0] 

        # 2, 3, 1, 5, 4
        # sorted:
        # 1, 2, 3, 4, 5