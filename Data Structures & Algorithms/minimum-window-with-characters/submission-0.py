class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # t = "XYZ"
        # t = {"X": 1, "Y":1, "Z": 1}
        # s_dict = {"O": 1, "U"..., "Z": 1, "Y":1, "X": 1}
        l = 0
        r = 0
        t_dict = {}
        for i in t:
            t_dict[i] = t_dict.get(i, 0) + 1

        final_dict = {}
        need_count = 0
        # s="ADOBECODEBANC"
        # t="ABC"
        final_record = [0, 0]
        final_compare = float('inf')
        for r in range(len(s)):
            final_dict[s[r]] = final_dict.get(s[r], 0) + 1
            
            if s[r] in t_dict and final_dict[s[r]] == t_dict[s[r]]:
                need_count += 1
            
            while need_count == len(t_dict):
                if final_compare > r - l + 1:
                    final_record = [l, r+1]
                    final_compare = r - l + 1
        
                final_dict[s[l]] -= 1
                if s[l] in t_dict and final_dict[s[l]] < t_dict[s[l]]:
                    need_count -= 1
                l += 1

        return s[final_record[0]: final_record[1]]
            