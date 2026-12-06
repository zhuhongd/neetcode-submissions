class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        final = []
        for number_of_time in range(2):
            for i in nums:
                final.append(i)

        return final