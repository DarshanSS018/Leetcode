class Solution(object):
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        l = []
        sum = 0
        for n in nums:
            sum += n
            l.append(sum)
        return l
        