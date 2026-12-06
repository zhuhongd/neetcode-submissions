# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0)
        dummy.next = head

        curr = dummy
        total_length = 0   #6
        counter = 0
         # [None, 1,2,3,4,5,6], k = 3
        while curr:
            curr = curr.next
            total_length += 1  #total_length = 6
        
        curr = head
        prev_group_tail = dummy
        prev = None
        while curr and total_length - counter > k:
            k_count = 0
            group_head = curr
            while k_count < k:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt
                k_count += 1
                counter += 1
                # [prev = 2, 1, None]
            prev_group_tail.next = prev
            group_head.next = curr
            prev_group_tail = group_head

        # if curr:
        #     prev.next = curr
        return dummy.next
  
#   prev: [2, 1, None]
# head: [3, 4, 5]