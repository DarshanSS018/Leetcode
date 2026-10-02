class Solution(object):
    def largestRectangleArea(self, heights):
        """
        :type heights: List[int]
        :rtype: int
        """

        # max_a = 0
        # for i in range(len(heights)):
        #     min_h =  float('inf')
        #     for j in range(i,len(heights)):
        #         width = ( j - i )+ 1
        #         min_h = min(min_h,heights[j])
        #         area = min_h * width
        #         max_a = max(max_a,area)
        # return max_a


        heights.append(0)
        stack = []
        max_a = 0
        for i in range(len(heights)):
            while stack and heights[i] < heights[stack[-1]]:
                height = heights[stack.pop()]
                if stack:
                    width = i - stack[-1] - 1
                else:
                    width = i
                area = height * width
                max_a = max(max_a,area)
            stack.append(i)
        return max_a

        