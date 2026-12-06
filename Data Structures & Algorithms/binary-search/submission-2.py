class Solution:
    def search(self, nums: List[int], target: int) -> int:
        a = {}

        for i, v in enumerate(nums):
            a[v] = i

        if target in a:
            return a[target]
        else:
            return -1