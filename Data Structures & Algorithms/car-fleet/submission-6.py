class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        final = []  #[(1,3), (4,2)]
        for i in range(len(position)):
            p = position[i]
            s = speed[i]
            final.append((p, s))

        final.sort()
        stack_fleets = []
        for i in range(len(final) - 1, -1, -1):
            time = (target - final[i][0]) / final[i][1]
            stack_fleets.append(time)

            if len(stack_fleets) > 1:
                if stack_fleets[-1] <= stack_fleets[-2]:
                    stack_fleets.pop()
        
        return len(stack_fleets)