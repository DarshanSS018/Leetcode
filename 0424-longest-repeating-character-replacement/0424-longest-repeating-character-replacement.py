class Solution(object):
    def characterReplacement(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """

        # max_l = 0
        # for i in range(len(s)):
        #     count = {}
        #     for j in range(i,len(s)):
        #         count[s[j]] = count.get(s[j],0) + 1
        #         max_f = max(count.values())
        #         replace = (j-i+1) - max_f
        #         if replace <= k:
        #             max_l = max(max_l,j-i+1)
        # return max_l
                





        l=0
        r=0
        leng=0
        seen={}
        for r in range(len(s)):
            if s[r] in seen:
                seen[s[r]] += 1
            else:
                seen[s[r]] = 1
            max_f = max(seen.values())
            if ((r-l+1) - max_f) > k:
                seen[s[l]]-=1
                l+=1
            leng = max(leng,r-l+1)
        return leng
        