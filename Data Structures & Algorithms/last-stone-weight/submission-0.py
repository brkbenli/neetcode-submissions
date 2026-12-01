class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        import heapq
        heap = [-i for i in stones]
        heapq.heapify(heap)
        print(heap)
        while len(heap) > 1:
            stoneA, stoneB = heapq.heappop(heap), heapq.heappop(heap)
            diff = -stoneA - (-stoneB)
            if diff != 0:
                heapq.heappush(heap, -diff)
        return -heap[0] if heap else 0 