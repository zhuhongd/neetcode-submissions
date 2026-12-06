class ListNode:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node

class LinkedList:
    def __init__(self):
        self.head = None

    def get(self, index: int) -> int:
        current = self.head
        i = 0
        while current is not None:
            if i == index:
                return current.value
            current = current.next
            i += 1
        return -1

    def insertHead(self, val: int) -> None:
        new_node = ListNode(val, self.head)
        self.head = new_node

    def insertTail(self, val: int) -> None:
        new_node = ListNode(val)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def remove(self, index: int) -> bool:
        if self.head is None:
            return False
        if index == 0:
            self.head = self.head.next
            return True
        current = self.head
        for _ in range(index - 1):
            if not current.next:
                return False
            current = current.next
        if current.next is None:
            return False
        current.next = current.next.next
        return True

    def getValues(self) -> list:
        final = []
        current = self.head
        while current:
            final.append(current.value)
            current = current.next
        return final
