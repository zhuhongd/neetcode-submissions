class Solution:
    def validPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1
        # count = 0
        def palindrome(s):
            l = 0
            r = len(s) - 1

            while l < r: 
                if s[l] == s[r]:
                    l += 1
                    r -= 1
                else:
                    return False
                
            return True
        
        while l < r:
            if s[l] == s[r]:
                l += 1
                r -= 1
            else:  # s="abbda"
                if palindrome(s[0:r] + s[r+1:]):
                    r -= 1
                elif palindrome(s[0:l] + s[l+1:]):
                    l += 1
                else:
                    return False
        return True
        
        # return palindrome(s) or palindrome(s[1:]) or palindrome(s[:-1])