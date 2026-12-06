class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        curr = []
        final = []

        def dfs(i):
            if i == len(nums):
                final.append(curr.copy())
                return
            dfs(i+1)
            curr.append(nums[i])

            dfs(i+1)
            curr.pop()
        dfs(0)
        return final
        