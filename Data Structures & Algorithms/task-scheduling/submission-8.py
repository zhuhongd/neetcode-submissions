class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        task_dict = defaultdict(int)

        for i in tasks: 
            task_dict[i] += 1       #{"A": 3, "B": 1, "C": 1}
        
        maxheap = []        #[-3, -1, -1]
        for i in task_dict.values():
            heapq.heappush(maxheap, -i)
        
        q = deque()
        time_sequence = 0
        while maxheap or q:
            time_sequence += 1

            if len(maxheap) > 0:
                occur = heapq.heappop(maxheap) + 1
                if occur != 0:
                    q.append((time_sequence + n, occur))
            
            if q and q[0][0] == time_sequence:  #(time_sequence, occur) (4, 2), (5, )
                heapq.heappush(maxheap, q[0][1])
                q.popleft()
        
        return time_sequence
