class Solution(object):
    def subarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        
        # count = 0
        # for i in range(len(nums)):
        #     total = 0
        #     for j in range(i,len(nums)):
        #         total += nums[j]
        #         if total == k:
        #             count += 1
        # return count

        count = 0
        total = 0
        s = {0:1}
        for n in nums:
            total += n
            if total - k in s:
                count += s[total - k]
            s[total] = s.get(total,0) + 1
        return count

                


        