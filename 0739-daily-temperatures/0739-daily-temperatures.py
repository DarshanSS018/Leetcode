class Solution(object):
    def dailyTemperatures(self, temperatures):
        """
        :type temperatures: List[int]
        :rtype: List[int]
        """
        # l = []
        # for i in range(len(temperatures)):
        #     count = 0
        #     if i == len(temperatures) - 1:
        #         l.append(0)
        #         continue
        #     for j in range(i+1,len(temperatures)):
        #         count += 1
        #         if j == (len(temperatures) - 1):
        #             if temperatures[j] <= temperatures[i]:
        #                 l.append(0)

        #         if temperatures[j] > temperatures[i]:
        #             l.append(count)
        #             break
        # return l



# playing using idices push and pop in thee stack
        n = len(temperatures)
        ans = [0]*n
        stack = []
        for i in range(n):
            while stack and temperatures[i] > temperatures[stack[-1]]:
                prev = stack.pop()
                ans[prev] = i - prev
            stack.append(i)
        return ans


        