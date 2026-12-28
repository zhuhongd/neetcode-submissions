class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        # leading_zero = True

        l = 0
        abbr_pter = 0
        while l < len(word) and abbr_pter < len(abbr):
            int_count = ""
            # when both char is the same, we move forward both pointers
            if word[l] == abbr[abbr_pter]:
                l += 1
                abbr_pter += 1
                continue
            # if there is leading 0, return false
            if abbr[abbr_pter] == "0":
                return False
            # if not 0, keep going forward and record the integer
            while abbr_pter < len(abbr) and abbr[abbr_pter].isdigit():
                int_count += abbr[abbr_pter]
                abbr_pter += 1
            # if it did not enter any conditions above, that means we are seeing two chars are different, for example "ab" != "ac"

            if int_count == "":
                return False
            l += int(int_count)

            # apple , a7
        return l == len(word) and abbr_pter == len(abbr)