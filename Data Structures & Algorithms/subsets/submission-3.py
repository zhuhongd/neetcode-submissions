class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # curr = []
        final = []

        def dfs(i, curr):
            if i == len(nums):
                final.append(curr.copy())
                return
            dfs(i+1, curr + [nums[i]])
            # curr.append(nums[i], curr)

            dfs(i+1, curr)
            # curr.pop()
        dfs(0, [])
        return final
        