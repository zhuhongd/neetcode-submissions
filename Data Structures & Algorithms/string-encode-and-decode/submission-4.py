class Solution:

    def encode(self, strs: List[str]) -> str:
        final = ""
        for i in strs:
            word_record = ""
            length_strs = len(i)
            word_record = str(length_strs) + "#" + i
            final += word_record
        
        return final 

    "5#Hello5#World"
    def decode(self, s: str) -> List[str]:
        i = 0
        j = 0
        final = []
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1 #1
            total_count = int(s[i:j]) #5
            temp = s[j+1:j+total_count+1] #[2:7]
            final.append(temp)
            i = j+total_count+1
    
        return final