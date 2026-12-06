# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        final = []
        begin = deque()
        if not root:
            return []
        begin.append(root)

        while len(begin) > 0:
            temp = []
            for i in range(len(begin)):
                record_root = begin.popleft()
                temp.append(record_root.val)
                if record_root.left:
                    begin.append(record_root.left)
                if record_root.right:
                    begin.append(record_root.right) 
            final.append(temp)               
        
        return final
