class Solution(object):
    def longestOnes(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)
        max_ans = 0
        count_zero = 0
        left = 0
        for i in range(n):
            if nums[i]==0:
                count_zero+=1
            while count_zero>k:
                if nums[left]==0:
                    count_zero-=1
                left+=1
            max_ans=max(max_ans,i-left+1)
        return max_ans
