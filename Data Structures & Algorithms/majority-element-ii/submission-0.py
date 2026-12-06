class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        hashmap = {}
        for i in nums:
            hashmap[i] = hashmap.get(i, 0) + 1 # count number of occurance
        
        final = []
        for i in hashmap:
            if hashmap[i] > (len(nums)/3):
                final.append(i)
        
        return final