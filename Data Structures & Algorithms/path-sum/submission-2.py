# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        def dfs(root, target):
            # if im a leaf node
            if not root:
                return False
            target += root.val
            if not root.left and not root.right:
                return target == targetSum

            

            return dfs(root.left, target) or dfs(root.right, target)
        
        return dfs(root, 0)
