class MinStack:

    def __init__(self):
        self.minimum = float('inf')
        self.stack = []
        self.min_stack = []        

# [1, 2, 0, -2, 3, -3] -> 1, 1, 0, -2, -2, -3
    def push(self, val: int) -> None:
        self.stack.append(val)
        self.minimum = min(val, self.min_stack[-1] if self.min_stack else val)
        self.min_stack.append(self.minimum)

    def pop(self) -> None:
        self.stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        if self.stack:
            return self.stack[-1]

    def getMin(self) -> int:
        if self.min_stack:
            return self.min_stack[-1]
