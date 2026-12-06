class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        a = set()
        l = 0
        r = 0
        count = 0
       
        while r < len(s):
            if s[r] not in a:
                a.add(s[r])
                r += 1
                count = max(count, r - l)
            else:
                a.remove(s[l])
                l += 1
                
        return count
