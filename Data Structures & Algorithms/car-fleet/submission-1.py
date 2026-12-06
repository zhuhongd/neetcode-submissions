class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pairs = []
        r = 0
        while r != len(position):
            pairs.append((position[r], speed[r]))
            r += 1
        pairs.sort()
        
        totaltime = (target - pairs[-1][0]) / pairs[-1][1]  #this is the quickest ideally
        for i in range(len(pairs) - 2, -1, -1):
            currtime = (target - pairs[i][0]) / pairs[i][1]
            if currtime <= totaltime:  #[(1, 3), (4, 2)]
                pairs.pop()  
            else:
                totaltime = currtime 
        return len(pairs)
        