class MinStack:

    def __init__(self):
        self.store = []
        self.mincount = float('inf')
        self.topvalue = 0

    def push(self, val: int) -> None:
        self.store.append(val)
        if val < self.mincount:
            self.mincount = val
        self.topvalue = val

    def pop(self) -> None:
        self.store.pop()

    def top(self) -> int:
        return self.store[-1]

    def getMin(self) -> int:
        return min(self.store)
