# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        
        stack = []
        left_stack = []

        if not root:
            return []

        while root or stack:
            if root:
                stack.append(root.val)
                left_stack.append(root.left)
                root = root.right
            elif not root and left_stack:
                prev = left_stack.pop()
                root = prev
            else:
                return stack[::-1]