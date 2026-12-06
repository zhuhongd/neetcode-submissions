class Solution:
    def trap(self, height: List[int]) -> int:
        # if min(left_hand_side, right_hand_side) - h[i] > 0:
        #   append to list

        # prefix, suffix: 
        maxleft = 0
        maxleft_list = [0]
        for i in range(len(height)):
            if i == 0:
                continue
            # elif i == len(height) - 1:
            #     break
            else:
                maxleft = max(height[i-1], maxleft)
                maxleft_list.append(maxleft)
        # return maxleft_list
      #height = [0, 2, 0, 3, 1, 0, 1, 3, 2, 1]
        #left = [0, 0, 2, 2, 3, 3, 3, 3, 3]
        #right = [3, 3, 3, 3, 3, 3, 2, 1, 0]
        # min(maxleft, maxright)
        maxright = 0
        maxright_list = [0]
        for i in range(len(height)-1, -1, -1):
            if i == len(height)-1:
                continue
            # # elif i == 0:
            # #     break
            # else:
            maxright = max(height[i+1], maxright)
            maxright_list.insert(0, maxright)

        final = []
        for i in range(len(height)):
            water = min(maxleft_list[i], maxright_list[i])
            if water - height[i] > 0:
                final.append(water - height[i])
        count = 0
        for i in final:
            count += i
        return count            
        # print(maxright_list)