class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        adj = defaultdict(list)
        # for i in range(n):
        #     adj[n] = []
        # 0: [ [10, 1], [3, 2] ]
        # 1: [ [2, 3] ]
        
        for source, destination, weight in edges:
            adj[source].append((weight, destination))

        shortest = {}
        minHeap = [(0, src)]

        while minHeap:
            weight, node = heapq.heappop(minHeap)
            if node in shortest:
                continue
            shortest[node] = weight

            for i in adj[node]:
                weight_adj, destination_adj = i
                heapq.heappush(minHeap, ((weight_adj + weight), destination_adj))
        for i in range(n):
            if i not in shortest:
                shortest[i] = -1
        return shortest