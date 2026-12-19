class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        if nums is None:
            return None
        if len(nums)==1:
            return 0
        if len(nums)==2:
            if nums[0]>nums[1]:
                return 0
            elif nums[1]>nums[0]:
                return 1
            else:
                return None           
        for i in range(len(nums)):
            if i==0:
                if nums[0]>nums[1]:
                    return 0   
            if i==len(nums)-1:
                if nums[i] >nums[i-1]:
                    return i

            if nums[i-1]<nums[i] and nums[i+1]<nums[i]:
                return i
  
        return None        
