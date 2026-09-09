class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        # seen=[]
        # for i in nums:
        #     if i in seen:
        #         return True
        #     seen.append(i)
        # return False

        seen=set()
        for i in nums:
            if i in seen:
                return True
            seen.add(i)
        return False