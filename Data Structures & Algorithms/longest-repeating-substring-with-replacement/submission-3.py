class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        a = {} # {x:1, y:2.}..
        l = 0
        maxvalue = 0
        final = 0
        # "ABBAABBB", k = "2"
        for r in range(len(s)):
            a[s[r]] = a.get(s[r], 0) + 1
            maxvalue = max(maxvalue, a[s[r]])
            while (r - l + 1) - maxvalue > k:
                a[s[l]] -= 1
                l += 1
            final = max(final, r - l + 1)
        return final