class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        final = [0] * len(temperatures)   #[0, 0, 0, ...]
        stack = []  #(index, value)
        for i, v in enumerate(temperatures):  #1, 38
            while len(stack) != 0 and v > stack[-1][1]:
                v_i = stack.pop()
                final[v_i[0]]= i - v_i[0]
            stack.append((i, v))
        return final
