# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        def dfs(root, maxval):
            if not root:
                return 0
            if root.val >= maxval:
                res = 1
            else:
                res = 0
            maxval = max(root.val, maxval)
            res += dfs(root.left, maxval)
            res += dfs(root.right, maxval)
            return res
        return dfs(root, root.val)
        # def path_no_bigger(lst, val):
        #     # go through entire list, if any val > bigger val, (except the last one) return false
        #     for i range(: len(lst)-1):
        #         if lst[i] > val:
        #             return False
                
        #     if lst[-1] > val:
        #         return True
        #     return False