class Solution(object):
    def findMaxLength(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # max_l = 0
        # for i in range(len(nums)):
        #     z = 0
        #     one = 0
        #     for j in range(i,len(nums)):
        #         if nums[j] == 0:
        #             z += 1
        #         else:
        #             one += 1
        #         if z == one:
        #             max_l = max(max_l,j-i+1)
        # return max_l


# find prefix sum then analyse for algo then ull understand this logic keep 0 as -1 and 1 as +1 for prefix sum
        total = 0
        max_l = 0
        s = {}
        for i in range(len(nums)):
            if nums[i] == 1:
                total += 1
            else:
                total -= 1
            if total == 0:
                max_l = max(max_l,i+1)
            if total in s:
                max_l = max(max_l,i-s[total])
            else:
                s[total] = i
        return max_l
            

