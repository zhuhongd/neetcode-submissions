class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        a = set()

        l = 0
        count = 1
        #  s = "zxyzxyz"
        if len(s) == 0:
            return 0
        for r in range(len(s)):
            while s[r] in a:
                a.remove(s[l])
                # a = set()
                # a.add(s[r])
                l += 1
            a.add(s[r])
            count = max(count, r - l + 1)
        return count