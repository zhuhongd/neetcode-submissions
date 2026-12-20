class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        
        #compare its prefix and postfix
        prefix = []
        temp_pre = 0
        for i in nums:
            temp_pre += i
            prefix.append(temp_pre)

        #prefix [1, 8, 11, 17, 22, 28]
        #postfix[28, 27, 20 ,17, 11, 6]
        postfix = []
        temp_post = 0
        for i in nums[::-1]:
            temp_post += i
            postfix.insert(0, temp_post)

        for i in range(len(nums)):
            if prefix[i] == postfix[i]:
                return i

        return -1


        # [2, 3, 2]
        # [2, 0, -1]