# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        second = slow.next
        slow.next = None
        prev = None

        while second:
            nxt = second.next
            second.next = prev
            prev = second
            second = nxt 
        # head = [2, 4]
        # prev = [8, 6]
        while prev:
            h_nxt = head.next
            p_nxt = prev.next
            head.next = prev
            prev.next = h_nxt
            head = h_nxt
            prev = p_nxt