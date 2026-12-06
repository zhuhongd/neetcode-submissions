class MedianFinder:

    def __init__(self):
        self.store = []
        

    def addNum(self, num: int) -> None:
        self.store.append(num)
        self.store.sort()
    def findMedian(self) -> float:
        # 5 -> 3.    7 -> 
        if len(self.store) == 1:
            return self.store[0]

        if len(self.store) % 2 == 1:
            return self.store[len(self.store) // 2]
        
        else:
            return (self.store[len(self.store) // 2 ] + self.store[len(self.store) // 2 - 1]) / 2
