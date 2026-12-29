class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        monotonic_stack = []
        # [30,29,28,31,35,40,28]

        #[(0, 30), [1, 29], [2, 28], ]
        stack = [0] * len(temperatures)
        # mins_so_far = 
        for i in range(len(temperatures)):
            while monotonic_stack and temperatures[i] > monotonic_stack[-1][1]:
                index, popped_value = monotonic_stack.pop()
                stack[index] = i - index
            
            monotonic_stack.append([i, temperatures[i]])
        
        return stack