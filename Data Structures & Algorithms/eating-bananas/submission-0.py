class Solution:

    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        l = 1
        r = max(piles)
        max_number = float('inf')
        temp_count = 0

        while l <= r:
            mid = (r + l) // 2
            for i in piles:
                temp_count += math.ceil(i / mid)
            if temp_count <= h:
                max_number = min(mid, max_number)
                r = mid - 1
            elif temp_count > h:
                l = mid + 1
            temp_count = 0
        return max_number
