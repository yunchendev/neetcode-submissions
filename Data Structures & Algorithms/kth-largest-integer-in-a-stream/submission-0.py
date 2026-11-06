class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.min_heap, self.k = nums, k
        # create the heap with the values in nums
        heapq.heapify(self.min_heap)
        # pop until min_heap has the same length as k
        while len(self.min_heap) > k:
            heapq.heappop(self.min_heap)

    def add(self, val: int) -> int:
        heapq.heappush(self.min_heap, val)
        # push val into the min_heap
        if len(self.min_heap) > self.k:
            # if the size of the heap is larger than k, pop values
            heapq.heappop(self.min_heap)
        return self.min_heap[0]
        
