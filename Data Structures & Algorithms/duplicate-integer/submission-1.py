class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dict_temp = {}
        for i in nums:
            if i in dict_temp:
                dict_temp[i] += 1
            else:
                dict_temp[i] = 1

        for elements in dict_temp:
            if dict_temp[elements] > 1:
                return True
        
        return False
         