class Solution(object):
    def minBitFlips(self, start, goal):
        """
        :type start: int
        :type goal: int
        :rtype: int
        """
        n = start^goal
        count = 0
        for i in range(33):
            if n&(1<<i):
                count+=1    
        return count    