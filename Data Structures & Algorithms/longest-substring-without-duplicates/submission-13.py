class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        a = set()
        maximum = 0
        l = 0
        r = 0

        # if s = "zxyzxyz"
        while r != len(s):
            if s[r] not in a:
                a.add(s[r])
                r += 1
                maximum = max(maximum, r - l)

            else:
                a.remove(s[l])
                l += 1
        return maximum