class MinStack:

    def __init__(self):
        self.store = []
        self.mincount = float('inf')
        self.minstack = []

    def push(self, val: int) -> None:
        self.store.append(val)
        if len(self.minstack) > 0:
            val = min(val, self.minstack[-1])
        self.minstack.append(val)

    def pop(self) -> None:
        self.store.pop()
        self.minstack.pop()
    def top(self) -> int:
        return self.store[-1]

    def getMin(self) -> int:
        return self.minstack[-1]