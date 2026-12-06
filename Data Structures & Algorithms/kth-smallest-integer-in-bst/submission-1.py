# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# inorder traversal -> [2, 3, 4, 5, 6, 7]
# preorder traversal -> 
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        final = []
        def dfs(root):
            if not root:
                return

            dfs(root.left)
            final.append(root.val)
            dfs(root.right)

        dfs(root)
        return final[k-1]