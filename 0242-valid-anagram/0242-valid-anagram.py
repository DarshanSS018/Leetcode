class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        # s1={}
        # s2={}
        # if len(s) != len(t):
        #     return False
        # for i in range(len(s)):
        #     if s[i] in s1:
        #         s1[s[i]]+=1
        #     else:
        #         s1[s[i]]=1
        #     if t[i] in s2:
        #         s2[t[i]]+=1
        #     else:
        #         s2[t[i]]=1
        # if s1 == s2:
        #     return True
        # return False

        return sorted(s) == sorted(t)