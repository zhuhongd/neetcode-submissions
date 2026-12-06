class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        hashset = {}
        for i in nums:
            hashset[i] = hashset.get(i, 0) + 1
        
        for i in hashset:
            if hashset[i] > len(nums)/2:
                return i