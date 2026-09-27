class Solution(object):
    def minWindow(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: str
        """
        # if len(t)>len(s):
        #     return "" 
        # min_l = float('inf')
        # ans =""
        # for i in range(len(s)):

        #     for j in range(i,len(s)):
        #         count = {}
        #         window = s[i:j+1]
        #         for c in window:
        #             count[c] = count.get(c,0) + 1

        #         valid = True
        #         for c in t:
        #             if c not in count or count[c] < t.count(c):
        #                 valid = False
        #                 break

        #         if valid:
        #             if len(window) < min_l:
        #                 min_l = len(window)
        #                 ans = window
        # return ans
                


# also sexy logic
        if len(t)>len(s):
            return ""   
        need = {}
        for c in t:
            need[c] = need.get(c,0) + 1

        have ={}
        left =0
        formed = 0
        min_l = float('inf')
        ans =""
        
        for right in range(len(s)):
            c = s[right]
            have[c] = have.get(c,0) + 1

            if c in need and have[c] == need[c]:
                formed +=1

            while formed == len(need):
                if right-left+1 < min_l:
                    min_l = right-left+1
                    ans = s[left:right+1]

                left_char = s[left]
                have[left_char] -= 1
                if left_char in need and have[left_char] < need[left_char]:
                    formed -= 1
                left += 1
        return ans
                


