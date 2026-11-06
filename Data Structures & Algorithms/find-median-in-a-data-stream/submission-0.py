class MedianFinder:

    def __init__(self):
        self.small = []
        self.big = []
    def addNum(self, num: int) -> None:
        # 1. push to small (max_heap)
        heapq.heappush(self.small, -num)

        # 2. move the largest of small to large (min_heap)
        # to ensure that the halves are correctly sorted
        heapq.heappush(self.big, -heapq.heappop(self.small))

        # 3. keep the sizes balanced
        if len(self.big) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.big))

    def findMedian(self) -> float:
        if len(self.small) > len(self.big):
            return float(-self.small[0])
        else:
            return (-self.small[0] + self.big[0]) / 2.0

# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()