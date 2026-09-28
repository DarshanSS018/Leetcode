class Solution(object):
    def searchInsert(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        for i in range(len(nums)):
            if nums[i] == target:
                return i
            elif nums[i] < target:
                continue
            else:
                return i
        return len(nums)


        # l = 0
        # r = len(nums)-1
        # while l <= r:
        #     mid = (l+r)//2
        #     if nums[mid] == target:
        #         return mid
        #     elif nums[mid]>target:
        #         r = mid -1
        #     elif nums[mid]<target:
        #         l= mid+1
        #     else:
        #         return l+1