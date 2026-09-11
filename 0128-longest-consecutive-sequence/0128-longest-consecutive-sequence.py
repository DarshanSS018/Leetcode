class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # new = sorted(nums)
        # if not new:
        #     return 0
        # count = 1
        # max_c = 1
        # for i in range(len(new)-1):
        #     if new[i+1] == new[i] + 1:
        #         count +=1
        #         max_c = max(count,max_c)
        #     elif new[i+1] != new[i]:
        #         count = 1
    
        # return max_c

        max_c = 0
        s = set(nums)
        # if not s:
        #     return 0
        for n in s:
            if n-1 not in s:
                count =1 
                while n+count in s:
                    count +=1
                max_c = max(max_c,count)
        return max_c
        