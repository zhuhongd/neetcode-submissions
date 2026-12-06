class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        if len(stones) == 0:
            return 0
        if len(stones) == 1:
            return stones[0]
        stones.sort()

        if stones[-1] > stones[-2]:
            temp = stones[-1] - stones[-2]
            stones.pop(-2)
            stones[-1] = temp
        elif stones[-2] > stones[-1]:
            temp = stones[-2] - stones[-1]
            stones.pop()
            stones[-1] = temp
        else:
            stones.pop()
            stones.pop()
        
        return self.lastStoneWeight(stones)
