class Solution(object):
    def evalRPN(self, tokens):
        """
        :type tokens: List[str]
        :rtype: int
        """
        stack = []
        for s in tokens:
            if s not in ["+","-","*","/"]:
                stack.append(int(s))
            else:
                b = stack.pop()
                a = stack.pop()
                if s == "+":
                    stack.append(a+b)
                elif s == "-":
                    stack.append(a-b)
                elif s == "*":
                    stack.append(a*b)
                elif s == "/":
                    res = abs(a) // abs(b)
                    if (a<0) != (b<0):
                        res = -res
                    stack.append(res)
        return stack[-1]