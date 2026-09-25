class Solution(object):
    def characterReplacement(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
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
        