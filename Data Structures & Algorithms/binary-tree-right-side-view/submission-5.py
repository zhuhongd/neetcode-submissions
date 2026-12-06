# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        from collections import deque
        final = []
        queue = deque()
        if not root:
            return []
        queue.append(root)

        while len(queue) > 0:
            temp = []
            for i in range(len(queue)):
                value = queue.popleft()
                temp.append(value.val)
                if value.left:
                    queue.append(value.left)
                if value.right:
                    queue.append(value.right)
            final.append(temp[-1])
        
        return final


        