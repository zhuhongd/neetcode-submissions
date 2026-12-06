class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count_s = defaultdict(int)
        count_t = defaultdict(int)

        for i in s:
            count_s[i] += 1
        
        for i in t:
            count_t[i] += 1
        
        return count_s == count_t