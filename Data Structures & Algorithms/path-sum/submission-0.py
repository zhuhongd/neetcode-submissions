# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        final = []
        def dfs(root, target):
            nonlocal final
            if not root:
                return False
            final.append(root.val)
            if sum(final) == target and not root.left and not root.right:
                return True

            
            if dfs(root.left, target):
                return True
            
            if dfs(root.right, target):
                return True
            final.pop()
            return False
        
        return dfs(root, targetSum)
