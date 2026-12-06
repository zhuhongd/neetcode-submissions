# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        # l1 = [3, 2, 1],  l2 = [6, 5, 4]

        # [9, 7, 5]- > reverse again

        # l1 = [9], l2 = [9]
        # [18] -> len(node. val) > 10, 18 % 10 -> curr.self.val = 1, save = 18 % 10 =
# l1=[9,9,9,9,9,9,9]
# l2=[9,9,9,9]
    # 8 9 9 9 0 0 0 1
        carry = 0
        dummy = ListNode()
        curr = dummy
        while l1 or l2 or carry>0:
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0

            value = val1 + val2 + carry
            # if value > 10:
            carry = value // 10  # 1
            value = value % 10  # 8
            node = ListNode(value)
            curr.next = node
            curr = curr.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
        

        return dummy.next


        # curr = l1
        # prev_l1 = None
        # while curr:  #[None, 1, 2, 3]
        #     nxt = curr.next
        #     curr.next = prev_l1
        #     prev_l1 = curr
        #     curr = nxt

        # curr = l2
        # prev_l2 = None
        # while curr:  #[None, 1, 2, 3]
        #     nxt = curr.next
        #     curr.next = prev_l2
        #     prev_l2 = curr
        #     curr = nxt
        # # l1 = [9, 2], l2 = [9, 3] -> [1, 8, 5]
        # # [2, 9], [3, 9] -> [5, 8, 1]
        # # [8,1,5]

        # dummy = ListNode()
        # curr = dummy
        # while prev_l1:
        #     val = prev_l1.val + prev_l2.val  #18
        #     if val > 10:
        #         saved_next_value = val % 10  #8
        #         nxt = prev_l1.next  #nxt = 2
        #         middle = ListNode(1)  
        #         curr.next = middle  #[none, 1, 8, 5]
        #         curr.next.next = ListNode(saved_next_value)
        #         curr = curr.next.next
        #     else:
        #         node = ListNode(val)
        #         curr.next = node
        #         curr = curr.next
        #     prev_l1 = prev_l1.next
        #     prev_l2 = prev_l2.next
        
        # new_curr = dummy.next
        # prev = None
        # while new_curr:
        #     nxt = new_curr.next
        #     new_curr.next = prev
        #     prev = new_curr
        #     new_curr = nxt
        # return prev
            