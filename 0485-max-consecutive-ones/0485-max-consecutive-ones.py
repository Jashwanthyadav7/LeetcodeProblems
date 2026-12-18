class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        current_count = 0
        max_count = 0
        n = len(nums)
        j=0
        while j <n:
            if nums[j]==1:
                current_count+=1
                j+=1
            else:
                max_count = max(max_count,current_count)
                current_count = 0
                j+=1
        return max(max_count,current_count)
