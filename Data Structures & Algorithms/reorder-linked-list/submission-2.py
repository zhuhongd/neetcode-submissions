# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head.next
        #  head = [2,4,6,8]

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        curr = slow.next
        slow.next = None
        prev = None

        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        # prev = [8, 6]
        # head = [2, 4]

        curr = head
        while prev:
            nxt = curr.next
            prv = prev.next
            curr.next = prev
            prev.next = nxt
            curr = nxt
            prev = prv