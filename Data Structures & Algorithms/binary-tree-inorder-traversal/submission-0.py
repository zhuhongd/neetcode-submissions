# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        
        # stack = []
        # final = []
        # curr = root

        # while curr or stack:
        #     if curr:
        #         stack.append(curr)
        #         curr = curr.left
        #     else:
        #         curr = stack.pop()
        #         final.append(curr.val)
        #         curr = curr.right
        # return final

        total = [] 
        final = []

        while root or total:
            if root:
                total.append(root)
                root = root.left
            else:
                root = total.pop()
                final.append(root.val)
                root = root.right
        return final