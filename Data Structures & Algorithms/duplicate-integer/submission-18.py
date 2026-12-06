class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
         
        duplicate_container = set()
        for i in nums:
            if i not in duplicate_container:
                duplicate_container.add(i)
            else:
                return True
        
        return False