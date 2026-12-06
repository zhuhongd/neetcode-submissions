class Solution:
    def isPalindrome(self, s: str) -> bool:
        word = ""
        for i in s:
            if i.isalnum():
                word += i.lower()
        # word = "wasitacaroracatisaw"
        pointer = len(word) - 1
        for i in range(len(word)):
            if word[i] != word[pointer]:
                return False
            pointer -= 1
            if i > pointer:
                return True
        return True
        
