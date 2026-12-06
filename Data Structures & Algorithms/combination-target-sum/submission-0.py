class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        final = []
        curr = []
        def dfs(i, curr_sum):
            if i == len(nums):
                return
            if curr_sum == target:
                final.append(curr.copy())
                return

            if curr_sum > target:
                return

            curr.append(nums[i])
            dfs(i, curr_sum + nums[i])

            curr.pop()
            dfs(i+1, curr_sum)
        dfs(0, 0)
        return final
