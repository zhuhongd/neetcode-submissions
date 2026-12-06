class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        temp_dict = {} 
        final = []
        # a = "cat"
        # sorted(a) => ["a", "c", "t"] -> 

        for i in strs:
            sorted_word = "".join(sorted(i))   #{"act": ['cat']
            if sorted_word not in temp_dict:
                temp_dict[sorted_word] = [i]
            else:
                temp_dict[sorted_word].append(i)
        
        for each_word in temp_dict:
            final.append(temp_dict[each_word])
        
        return final 
