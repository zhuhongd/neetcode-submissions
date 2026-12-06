class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dict_temp = {}
        for i in nums:
            if i not in dict_temp:
                dict_temp[i] = 1
            else:
                return True
    
        return False
         