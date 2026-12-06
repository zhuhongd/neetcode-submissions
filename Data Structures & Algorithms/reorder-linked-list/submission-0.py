# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head.next
        # middle
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        temp_slow = slow.next
        slow.next = None
        # reverse middle
        prev = None
        
        while temp_slow:
            nxt = temp_slow.next
            temp_slow.next = prev
            prev = temp_slow
            temp_slow = nxt
            # slow = [6, 8]
        # prev = [8, 6]
        # [2,4]
        # nxt = None
        while prev and head:
            nxt = head.next
            prv = prev.next
            head.next = prev
            prev.next = nxt
            head = nxt
            prev = prv
        # head.next = nxt