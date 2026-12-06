class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = defaultdict(list)
        check_list = [i for i in range(1, n+1)] # [1, 2, 3, 4]
        # {1: [[1, 2], [4, 4]
        #  2: [[1, 3]]
        # ... }
        for i in times:
            source, destination, weight = i
            adj[source].append((weight, destination))
# 1 -> 2 -> 3
        shortest = {}
        minHeap = [[0, k]]

        while minHeap:
            weight, node = heapq.heappop(minHeap)
            if node in shortest:
                continue
            shortest[node] = weight
            for i in adj[node]:
                weight_adj, dest_adj = i
                heapq.heappush(minHeap, ((weight + weight_adj), dest_adj))
                
        print(shortest)
        for i in range(1, n+1):
            if i not in shortest:
                return - 1
        
        index = list(shortest.keys())[-1]
        print(index)
        return shortest[index]
