class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        
        
        total = []
        # nums = [-4,-1,-1,0,1,2]
        for i in range(len(nums)):
            if i> 0 and nums[i] == nums[i-1]:
                continue
            r = len(nums)-1
            l = i+1
            
            while l<r:
                s = nums[i]+nums[l]+nums[r]
                if s<0:
                    l += 1
                elif s>0:
                    r -=1
                else:
                    total.append([nums[i],nums[l],nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1


        return total

        