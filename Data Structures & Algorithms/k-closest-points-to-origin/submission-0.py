class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        import heapq
        from math import sqrt
        heap = []

        for i in range(len(points)):
            x = points[i][0]
            y = points[i][1]
            diff = sqrt(x**2 + y**2)
            heapq.heappush(heap, [diff, points[i]])
        print(heap)
        closePoints = []
        for i in range(k):
            closePoints.append(heapq.heappop(heap)[1])
        return closePoints