class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # max_total = float('-inf')
        # for i in range(len(nums)):
        #     total = 0 
        #     for j in range(i,len(nums)):
        #         total += nums[j]
        #         max_total = max(max_total,total)
        # return max_total

        max_total = float('-inf')
        total = 0 
        for i in range(len(nums)):
            total = max(nums[i],total+nums[i])
            max_total = max(max_total,total)
        return max_total