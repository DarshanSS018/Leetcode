class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        # new = []
        # for i in range(len(nums)):
        #     p = 1
        #     for j in range(len(nums)):
        #         if j == i:
        #             continue
        #         p *= nums[j]
        #     new.append(p)        
        # return new
        
        ans = [1]*len(nums)
        p = 1
        for i in range(len(nums)):
            ans[i]=p
            p *= nums[i]

        p = 1
        for i in range(len(nums)-1,-1,-1):
            ans[i] *= p
            p *= nums[i]
        return ans
            