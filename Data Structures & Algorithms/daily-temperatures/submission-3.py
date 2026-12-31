class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        final = [0] * len(temperatures)
        monotonic_stack = []
        for i in range(len(temperatures)):
            while monotonic_stack and monotonic_stack[-1][1] < temperatures[i]:
                index, val = monotonic_stack.pop()
                final[index] = i - index 

            monotonic_stack.append([i, temperatures[i]])
        return final
        # [0, 30]
