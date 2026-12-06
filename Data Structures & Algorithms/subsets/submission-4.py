class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        curr = []
        final = []

        def dfs(i):
            if i == len(nums):
                final.append(curr.copy())
                return
            # include i
            dfs(i+1)
            curr.append(nums[i])

            # not inlcude i
            dfs(i+1)
            curr.pop()
        dfs(0)
        return final

            # []
#     include1    not include 1  
#     [1]             []
# include2 notinclude   not include 2
# [1, 2] [1]        [2], []

        # return final
        