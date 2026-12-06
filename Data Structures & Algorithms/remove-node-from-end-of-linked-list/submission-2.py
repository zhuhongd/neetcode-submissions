# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode()
        slow = dummy
        dummy.next = head   #dummy = [none -> 1 -> 2]
        fast = head         #fast = [1 -> 2]
        if head.next is None:
            return None

        for i in range(n):      #n = 2, fast = None
            fast = fast.next

        curr = dummy
        while fast:
            fast = fast.next
            curr = curr.next
        
        curr.next = curr.next.next

        return dummy.next