class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0)
        dummy.next = head

        # Step 1: Count total number of nodes in the list
        curr = head
        total_length = 0
        while curr:
            curr = curr.next
            total_length += 1

        # Step 2: Reverse every k-group using pointers
        prev_group_tail = dummy  # This keeps track of the tail of the last processed group
        curr = head  # Start of the current group
        counter = 0

        while total_length - counter >= k:
            prev = None
            group_head = curr  # This is the start of the current k-group

            # Reverse k nodes
            for _ in range(k):
                nxt = curr.next     # Temporarily store the next node
                curr.next = prev    # Reverse the current node's pointer
                prev = curr         # Move `prev` forward (used as new head)
                curr = nxt          # Move `curr` forward to the next node
                counter += 1        # Track how many total nodes we've processed

            # After reversing k nodes:
            # prev = new head of reversed group
            # group_head = old head (now tail of the reversed group)
            # curr = the start of the next group (or None)

            prev_group_tail.next = prev         # Link previous group's tail to new head
            group_head.next = curr              # Link new tail (old head) to the rest of the list
            prev_group_tail = group_head        # Move prev_group_tail forward for next round

        return dummy.next  # Return the new head of the list (after dummy)
