class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        # calculate the distance for all
        distances = []
        res = []
        for x, y in points:
            distance = (x ** 2) + (y ** 2)
            distances.append([distance, x, y])
        
        heapq.heapify(distances)

        while len(res) < k:
            distance, x, y = heapq.heappop(distances)
            res.append([x, y])

        return res
