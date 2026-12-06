class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        word_dict = {}
        for i in s1:
            word_dict[i] = word_dict.get(i, 0) + 1
        
        # using sliding window to check the length of s1 in s2

        l = 0
        final_dict = {}
        for r in range(len(s2)):
            final_dict[s2[r]] = final_dict.get(s2[r], 0) + 1
            if r - l + 1 > len(s1):
                final_dict[s2[l]] -= 1
                if final_dict[s2[l]] == 0:
                    del final_dict[s2[l]]
                l += 1
            if final_dict == word_dict:
                return True
        
        return False
