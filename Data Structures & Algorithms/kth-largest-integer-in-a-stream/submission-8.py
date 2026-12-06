import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        # self.nums = nums
        self.largest = k
        heapq.heapify(nums)
        self.nums = nums

    def add(self, val: int) -> int:
        heapq.heappush(self.nums, val)
        return heapq.nlargest(self.largest, self.nums)[-1]
