class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        # r = 0
        char_store = {}
        count = 0
        for r in range(len(s)):
            char_store[s[r]] = char_store.get(s[r], 0) + 1
            while (r - l + 1) - max(char_store.values()) > k: # the windows size - most freq value >= k
                char_store[s[l]] -= 1
                l += 1
                
            count = max(count, r - l + 1)

        return count