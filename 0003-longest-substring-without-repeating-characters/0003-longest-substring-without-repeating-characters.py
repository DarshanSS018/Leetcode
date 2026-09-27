class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        # max_l = float('-inf')
        # for i in range(len(s)):
        #     seen = set()
        #     for j in range(i,len(s)):
        #         if s[j] in seen:
        #             break
        #         seen.add(s[j])
        #         max_l = max(max_l,j-i+1)
        # return max_l



        seen=set()
        l = 0
        r = 0
        leng =0
        for r in range(len(s)):
            while s[r] in seen:
                seen.remove(s[l])
                l += 1
            seen.add(s[r])
            leng = max(leng,r-l+1)
        return leng
            
        