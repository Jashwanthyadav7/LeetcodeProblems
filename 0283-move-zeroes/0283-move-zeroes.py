class Solution(object):
    def moveZeroes(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        low = 0
        high = 0
        for i in range(len(nums)):
            if nums[high]==0:
                high+=1

            elif nums[high]!=0:

                nums[low],nums[high]= nums[high],nums[low]
                high+=1
                low+=1

        return nums


            

