class Solution:
    def isPalindrome(self, s: str) -> bool:
        word = ""
        for i in s:
            if i.isalnum():
                word += i.lower()
        # word = "wasitacaroracatisaw"
        pointer_end = len(word) - 1
        pointer_begin = 0
        while pointer_begin < pointer_end:
            if word[pointer_end] != word[pointer_begin]:
                return False
            pointer_begin += 1
            pointer_end -= 1
        return True
        
