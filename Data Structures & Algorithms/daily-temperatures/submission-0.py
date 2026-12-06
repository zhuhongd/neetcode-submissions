class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        final = []
        l = 0
        r = 0

        while l < len(temperatures):
            while r < len(temperatures):
                r += 1
                if r == len(temperatures):
                    final.append(0)
                    break
                elif temperatures[r] > temperatures[l]:
                    final.append(r-l)
                    break
                
            l += 1
            r = l
        return final
                
