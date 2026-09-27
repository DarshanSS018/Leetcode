class Solution(object):
    def minSubArrayLen(self, target, nums):
        """
        :type target: int
        :type nums: List[int]
        :rtype: int
        """
        # total = 0
        # min_l = float('inf')
        # for i in range(len(nums)):
        #     total = 0
        #     for j in range(i,len(nums)):
        #         total+=nums[j]
        #         if total >= target:
        #             min_l = min(min_l,j-i+1)
        # if min_l == float('inf'):
        #     return 0
        # return min_l

# this logic is beautiful
        left = 0
        right = 0
        total = 0
        min_l = float('inf')
        for right in range(len(nums)):
            total+=nums[right]
            while total >= target:
                min_l = min(min_l,right-left+1)
                total -= nums[left]
                left += 1
        if min_l == float('inf'):
            return 0
        return min_l


        