class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        
        # s = set(nums)
        # i=0
        # for x in s:
        #     nums[i]=x
        #     i+=1
        # nums[:len(s)] = sorted(nums[:len(s)])

        # return len(s)


# two pointer
        l=0
        for r in range(1,len(nums)):
            if nums[r] != nums[l]:
                l+=1
                nums[l]=nums[r]
        return l +1
