class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        max_heap = []

        for i in range(len(nums)):
            heapq.heappush(max_heap, nums[i])

            if len(max_heap) > k:
                heapq.heappop(max_heap)

        return max_heap[0]