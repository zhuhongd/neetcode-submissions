class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        temp_dict = set()
        for i in nums:
            if i not in temp_dict:
                temp_dict.add(i)
            else:
                return True
        return False
