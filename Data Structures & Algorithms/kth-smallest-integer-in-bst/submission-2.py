# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        final = [] #[2,3,4,5]
        def dfs(root):
            nonlocal final
            if not root:
                return None
            
            dfs(root.left)
            final.append(root.val)
            dfs(root.right)
        
        dfs(root)
        return final[k-1]
