class Solution(object):
    def checkInclusion(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        # l = len(s1)
        # found = sorted(s1)
        # for i in range(len(s2) - l +1):
        #     window = s2[i:i+l]
        #     if sorted(window) == found:
        #         return True
        # return False
  

#   under this 2 optimised codes with same logic but one with smaller syntax
        # k = len(s1)
        # c1 = {}
        # c2 = {}
        # if len(s1) > len(s2):
        #     return False
        # for i in range(len(s1)):
        #     if s1[i] in c1:
        #         c1[s1[i]] += 1
        #     else:
        #         c1[s1[i]] = 1
        # for i in range(k):
        #     if s2[i] in c2:
        #         c2[s2[i]] += 1
        #     else:
        #         c2[s2[i]] = 1
        # if c1 == c2:
        #         return True
        # for i in range(k,len(s2)):
        #     if s2[i] in c2:
        #         c2[s2[i]] += 1
        #     else:
        #         c2[s2[i]] = 1
        #     c2[s2[i-k]] -= 1
        #     if c2[s2[i-k]] == 0:
        #         del c2[s2[i-k]]
        #     if c1 == c2:
        #         return True
        # return False


        k = len(s1)
        c1 ={}
        c2 ={}
        if len(s1) > len(s2):
            return False
        for c in s1:
            c1[c] = c1.get(c,0)+1
        for i in range(k):
            c2[s2[i]] = c2.get(s2[i],0)+1
        if c1 == c2:
            return True
        for i in range(k,len(s2)):
            c2[s2[i]] = c2.get(s2[i],0) + 1
            c2[s2[i-k]] -= 1
            if c2[s2[i-k]] == 0:
                del c2[s2[i-k]]
            if c1 == c2:
                return True
        return False

        