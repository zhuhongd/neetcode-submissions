class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        subs = [[]]
        for i in nums:
            bracket = []
            for sub in subs:
                temp = sub + [i]
                bracket.append(temp)
            subs.extend(bracket)
        return subs