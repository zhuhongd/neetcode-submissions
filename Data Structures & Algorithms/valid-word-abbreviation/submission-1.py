class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        # leading_zero = True

        l = 0
        abbr_pter = 0
        
        while l < len(word) and abbr_pter < len(abbr):
            count = ""

            if word[l] == abbr[abbr_pter]:
                # l += 1
                abbr_pter += 1
                l += 1
                continue

            if abbr[abbr_pter] == "0":
                return False

            while abbr_pter < len(abbr) and abbr[abbr_pter].isdigit():
                count += abbr[abbr_pter]
                leading_zero = False
                abbr_pter += 1
            
            if count == "":
                return False 
            l += int(count)
            # if word[l] != abbr[abbr_pter-1]:
                # return False
        
        return l == len(word) and abbr_pter == len(abbr)