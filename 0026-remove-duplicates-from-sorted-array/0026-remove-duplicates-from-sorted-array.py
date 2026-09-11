class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        
        s = set(nums)
        i=0
        for x in s:
            nums[i]=x
            i+=1
        nums[:len(s)] = sorted(nums[:len(s)])
        return len(s)