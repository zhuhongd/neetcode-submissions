class Solution:
    def isPalindrome(self, x: int) -> bool:
        x = str(x)

        if x[0] == "-":
            return False

        l, r = 0, len(x) - 1
        # 121
        while l < r:
            if x[l] == x[r]:
                l += 1
                r -= 1
            else:
                return False
        
        return True