class Solution(object):
    def hammingWeight(self, n):
        """
        :type n: int
        :rtype: int
        """
        count = 0
        p = bin(n)[2:]
        for nums in p:
            if nums=="1":
                count+=1
        return count