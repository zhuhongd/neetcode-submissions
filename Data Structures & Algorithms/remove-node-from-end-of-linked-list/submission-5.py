# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode()
        dummy.next = head  # None -> 1 -> 2 -> 3 ..
        slow, fast = dummy, head
        
        for i in range(n):
            fast = fast.next

        if fast is None:
            slow.next = slow.next.next
            return dummy.next

        while fast:
            slow = slow.next   #1 , 2
            fast = fast.next #3 , None

        slow.next = slow.next.next

        return dummy.next