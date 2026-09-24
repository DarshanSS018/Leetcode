class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # s ={}
        # for n in nums:
        #     if n in s:
        #         s[n]+=1
        #     else:
        #         s[n]=1

        # for n in s:
        #     if s[n] > (len(nums)//2):
        #         return n


        val = 0
        c = 0
        for n in nums:
            if c ==0:
                val = n
            if n == val:
                c+=1
            else:
                c-=1
        return val


        