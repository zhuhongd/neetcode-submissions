class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        l = 0
        r = len(s) - 1

        while l < r:
            temp_l = s[l]
            temp_r = s[r]
            s[l] = temp_r
            s[r] = temp_l
            l += 1
            r -= 1

        
        # "abcde"
        # "dcba"

