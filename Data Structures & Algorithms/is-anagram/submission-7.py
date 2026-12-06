class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dict_1 = {}
        dict_2 = {}
        
        {"r": 1, "a": 2}
        for char in s:
            dict_1[char] = dict_1.get(char, 0) + 1
            # if char not in dict_1:
            #     dict_1[char] = 1
            # else:
            #     dict_1[char] += 1
        for char in t:
            dict_2[char] = dict_2.get(char, 0) + 1

        return dict_1 == dict_2