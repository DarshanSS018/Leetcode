class Solution(object):
    def maxSubarraySumCircular(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # n = len(nums)
        # max_total = float('-inf')
        # for i in range(n):
        #     total =0
        #     for j in range(i,i+n):
        #         total += nums[j%n]
        #         max_total = max(max_total,total)
        # return max_total

        total = sum(nums)
        max_cur = nums[0]
        max_total = nums[0]

        min_cur = nums[0]
        min_total = nums[0]

        for i in range(1,len(nums)):
            max_cur = max(nums[i],max_cur + nums[i])
            max_total = max(max_total,max_cur)
            min_cur = min(nums[i],min_cur + nums[i])
            min_total = min(min_cur,min_total)
        if max_total < 0:
            return max_total
        return max(max_total,total - min_total)
