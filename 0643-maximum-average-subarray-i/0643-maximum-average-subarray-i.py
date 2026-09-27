class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        # max_a = float('-inf')
        # for i in range((len(nums)-k)+1):
        #     total = 0
        #     for j in range(i,k+i):
        #         total += nums[j]
        #     avg = (total / float(k))
        #     max_a = max(max_a,avg)
        # return max_a 

        total = sum(nums[:k])
        max_a = float(total)/float(k)
        for i in range(k,len(nums)):
            total -= nums[i-k]
            total += nums[i]
            max_a = max(max_a,(total / float(k)))
        return max_a 
            
        
        