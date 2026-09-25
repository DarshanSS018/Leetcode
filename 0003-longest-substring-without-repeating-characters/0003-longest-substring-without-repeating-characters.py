class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        seen=set()
        l = 0
        r = 0
        leng =0
        for i in range(len(s)):
            while s[r] in seen:
                seen.remove(s[l])
                l += 1
            
            else:
                seen.add(s[r])
            
            leng = max(leng,r-l+1)
            r+=1
        return leng
            

        