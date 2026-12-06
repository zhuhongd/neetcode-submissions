class Solution:
    def maxProbability(self, n: int, edges: List[List[int]], succProb: List[float], start_node: int, end_node: int) -> float:
        adj = defaultdict(list)

        for i in range(len(edges)):
            start, end = edges[i]
            success_prob = succProb[i]
            adj[start].append((-success_prob, end))
            adj[end].append((-success_prob, start))
        # {0: [[-0.5, 1], [-0.2, 2], }
        # print(adj)
        shortest = {}
        minHeap = [[-1, start_node]]
        while minHeap:
            prob, start = heapq.heappop(minHeap)
            if start in shortest:
                continue
            shortest[start] = prob
            for i in adj[start]:
                prob_2, start_2 = i
                heapq.heappush(minHeap, [-(prob * prob_2),start_2])
        print(shortest)
        if end_node not in shortest:
            return 0
        return -shortest[end_node]