class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        a = set()
        maximum = 0
        l = 0
        r = 0

        # if s = "zxyzxyz"
        while r != len(s):
            while s[r] in a:
                a.remove(s[l])
                l += 1
            a.add(s[r])
            r += 1
            # r += 1 #3
            maximum = max(maximum, r - l)
        return maximum