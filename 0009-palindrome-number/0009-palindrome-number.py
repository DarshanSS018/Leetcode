class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        # s = str(x)
        # return s == s[::-1]

        m = x
        rev = 0
        while(x > 0):
            rem = x % 10
            rev = (rev * 10) + rem
            x = x / 10
        return int(rev) == m
        

        