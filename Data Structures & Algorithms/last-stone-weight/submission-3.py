class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = []
        for i in stones:   
            heapq.heappush(heap, -i)
        
        while len(heap) > 1:   #[-6, -4, -3, -2, -2]
            biggest = heapq.heappop(heap)
            second = heapq.heappop(heap)
            if abs(biggest) > abs(second):
                val = biggest - second
                heapq.heappush(heap, val)
        
        if len(heap) == 0:
            return 0
        return -heap[0]
        