class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        # new = ""
        # for ch in s:
        #     if ch.isalnum():
        #         new+=ch.lower()
        # if new == new[::-1]:
        #     return True
        # else:
        #      return False

        l = 0
        r = len(s)-1
        while (l<r):
            if not s[l].isalnum():
                l+=1
                continue
            if not s[r].isalnum():
                r-=1
                continue
            if s[l].lower() != s[r].lower():
                return False
            l+=1
            r-=1
        return True
