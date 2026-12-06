class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # [2 , 3, 6, 2, 4] -> [6, 4, 3, 2, 2]
        heap = []
        temp = []
        for i in stones:
            heapq.heappush(heap, -i)
        theHeap = heap.copy()
        while len(heap) > 1:
            biggest = heapq.heappop(heap)
            second = heapq.heappop(heap)
            diff = abs(biggest) - abs(second)
            heapq.heappush(heap, -diff)
        
        return -heap[0]
        