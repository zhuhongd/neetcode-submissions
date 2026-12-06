class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        n = len(nums)
        l = 0
        r = 0
        total = 0
        shortest = float('inf')
        while r < n:
            total += nums[r]
            while total >= target:
                shortest = min(shortest, r - l + 1)
                total -= nums[l]
                l += 1
            r += 1
        return shortest if shortest != float('inf') else 0
