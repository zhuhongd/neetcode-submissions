class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        task_dict = defaultdict(int)

        for i in tasks:
            task_dict[i] += 1       #{"x":2, "y":2}
        
        maxheap = [-task_dict[i] for i in task_dict]    # [-2, -2]
        heapq.heapify(maxheap)

        times = 0
        q = deque()

        while maxheap or q:
            times += 1

            if len(maxheap) > 0:
                count = heapq.heappop(maxheap) + 1
                if count != 0:
                    q.append((count, times + n))
                
            if q and q[0][1] == times:
                heapq.heappush(maxheap, q[0][0])
                q.popleft()
        return times