class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # [-4, -1, -1, 0, 1, 2]
        l1 = 0
        seen = set()
        nums.sort()
        final = []
        while l1 < len(nums)-2:
            while nums[l1] in seen and l1 < len(nums) - 2:
                l1 += 1
            
            if nums[l1] > 0:
                return final
            l2 = l1 + 1
            r1 = len(nums) - 1
            seen_within_loop = set()
            while l2 < r1:
                
                while nums[l2] in seen_within_loop:
                    l2 += 1
                if l2 == r1:
                    break
                value = nums[l1] + nums[l2] + nums[r1]
                if value > 0:
                    r1 -= 1
                elif value < 0:
                    seen_within_loop.add(nums[l2])
                    l2 += 1
                else:
                    final.append([nums[l1], nums[l2], nums[r1]])
                    seen_within_loop.add(nums[l2])
                    l2 += 1
                    r1 -= 1
                    
            seen.add(nums[l1])
        return final