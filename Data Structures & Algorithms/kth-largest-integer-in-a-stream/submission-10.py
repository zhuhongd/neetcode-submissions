class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        heapq.heapify(nums)
        self.nums = nums
        self.klargest = k

    def add(self, val: int) -> int:
        heapq.heappush(self.nums, val)

        return heapq.nlargest(self.klargest, self.nums)[-1]