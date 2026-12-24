class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean_str = ""
        for i in s:
            if i.isalpha() or i.isnumeric():
                clean_str += i
# wasitacaroracatisaw
        # return clean_str
        l = 0
        r = len(clean_str) - 1
        while l < r:
            if clean_str[l].lower() != clean_str[r].lower():
                return False
            l += 1
            r -= 1
        return True 

        
