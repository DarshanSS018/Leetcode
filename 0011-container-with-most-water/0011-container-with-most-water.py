class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """

        # h = height
        # max_a = 0
        # for i in range(len(h)):
        #     for j in range(i+1,len(h)):
        #         w = j-i
        #         a = w * min(h[i],h[j])
        #         if a > max_a:
        #             max_a = a
        # return max_a

        h = height
        l =0
        r=len(h)-1
        max_a = 0
        while l<r:
            w = r-l
            a=w*min(h[l],h[r])
            max_a = max(max_a,a)
            if h[l]>h[r]:
                r-=1
            else:
                l+=1
        return max_a

