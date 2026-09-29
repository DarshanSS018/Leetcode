class Solution(object):
    def findMin(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # small = nums[0]
        # for i in range(1,len(nums)):
        #     small = min(nums[i],small)
        # return small

        l = 0 
        r = len(nums)-1
        while l < r:
            mid = ( l+r ) // 2
            if nums[mid] > nums[r]:
                l = mid + 1
            else:
                r = mid
        return nums[l]
        