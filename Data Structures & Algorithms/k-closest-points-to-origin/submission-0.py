class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        l = 0
        max_num = 0
        final = []
        while l < len(points):
            x2 = points[l][0]
            y2 = points[l][1]
            val = math.sqrt(x2**2 + y2**2)
            heapq.heappush(final, [val, x2, y2])
            l += 1
        f = []
        for i in range(k):
            f.append(heapq.heappop(final)[1:])
        
        return f