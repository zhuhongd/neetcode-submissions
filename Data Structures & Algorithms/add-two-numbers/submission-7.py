# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        final = []
        carryover = 0
        dummynode = ListNode()
        curr = dummynode
        while l1 or l2:
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0
            
            if val1 + val2 + carryover >= 10:
                finalvalue = val1 + val2 - 10 + carryover
                carryover = 1
            else:
                finalvalue = val1 + val2 + carryover
                if finalvalue >= 10:
                    carryover = 1
                else:
                    carryover = 0
            thenode = ListNode(finalvalue)
            curr.next = thenode
            curr = curr.next

            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None

        if carryover == 1:
            curr.next = ListNode(1)
        return dummynode.next


        # l1 = [2,6,3,5], l2 = [4,5,6]    

        # 5362 + 654 = 6016
        # [6, 1, 0, 6]