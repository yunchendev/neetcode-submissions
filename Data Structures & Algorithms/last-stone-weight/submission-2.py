class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-stone for stone in stones]
        self.max_heap = stones
        
        heapq.heapify(self.max_heap)

        # at this point we will have a max heap

        while len(self.max_heap) > 1:
            stone_x = heapq.heappop(self.max_heap)
            stone_y = heapq.heappop(self.max_heap)

            if stone_x < stone_y:
                heapq.heappush(self.max_heap, -(stone_y - stone_x))

        heapq.heappush(self.max_heap, 0)
        return abs(self.max_heap[0])
