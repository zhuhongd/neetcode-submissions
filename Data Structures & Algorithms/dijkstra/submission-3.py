class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        adj = defaultdict(list)
        # for i in range(n):
        #     adj[n] = []
        # 0: [ [10, 1], [3, 2] ]
        # 1: [ [2, 3] ]
        for i in edges:
            source, destination, weight = i
            adj[source].append([weight, destination])
        
        shortest = {}
        minHeap = [[0, src]]

        while minHeap:
            weight, source = heapq.heappop(minHeap)
            if source in shortest:
                continue
            shortest[source] = weight
            for i in adj[source]:
                weight_2, source_2 = i
                heapq.heappush(minHeap, [weight + weight_2, source_2])
        for i in range(n):
            if i not in shortest:
                shortest[i] = -1
        return shortest