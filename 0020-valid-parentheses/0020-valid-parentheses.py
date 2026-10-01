class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """

        while '()' in s or '{}' in s or '[]' in s:
            s = s.replace('()',"")
            s = s.replace('{}',"")
            s = s.replace('[]',"")
        return s == ""



        # stack = []
        # matches = {
        #     ')' : '(',
        #     '}' : '{',
        #     ']' : '['
        # }
        # for c in s:
        #     if c not in matches:
        #         stack.append(c)
        #     else:
        #         if stack and stack[-1] == matches[c]:
        #             stack.pop()
        #         else:
        #             return False
        # return len(stack) == 0