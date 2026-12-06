# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        node_storage = []
        
        for nodes in lists:
            while nodes:
                node_storage.append(nodes.val)
                nodes = nodes.next
        
        node_storage.sort()
        
        dummy = ListNode()
        curr = dummy
        for value in node_storage:
            curr.next = ListNode(value)
            curr = curr.next
        
        return dummy.next


        print(node_storage)