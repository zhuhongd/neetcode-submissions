"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        hashmap = {None: None}
        curr = head

        if head is None:
            return None
        while curr:
            currentNode = Node(curr.val)
            hashmap[curr] = currentNode  #{"1": NODE(1), "2": Node(2)}
            curr = curr.next

        curr = head
        while curr:
            copynode = hashmap[curr]
            copynode.next = hashmap[curr.next]
            copynode.random = hashmap[curr.random]
            curr = curr.next
        return hashmap[head]