# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        
        def dfs(root):
            if not root:
                return (0, 0)
            
            left_with_root, left_without = dfs(root.left)
            right_with_root, right_without = dfs(root.right)

            withRoot = root.val + left_without + right_without
            withoutRoot = max(right_with_root, right_without) + max(left_with_root, left_without)

            return (withRoot, withoutRoot)
            
        return max(dfs(root))