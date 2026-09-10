class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        s={}
        for n in nums:
            if n in s:
                s[n]+=1
            else:
                s[n]=1
        l = []
        a = sorted(s.items(), key = lambda x:x[1],reverse = True)
        for i in range(k):
            l.append(a[i][0])
        return l

        