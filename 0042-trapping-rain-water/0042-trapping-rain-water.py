class Solution(object):
    def trap(self, height):
        """
        :type height: List[int]
        :rtype: int
        """

        # water = 0
        # for i in range(len(height)):
        #     l_max = max(height[:i+1])
        #     r_max = max(height[i:])
        #     val = min(l_max,r_max) - height[i]
        #     water += val
        # return water

        l,r = 0,len(height)-1
        l_max,r_max,water=0,0,0
        while l < r:
            if height[l] <= height[r]:
                if height[l] >= l_max:
                    l_max = height[l]
                else:
                    water += l_max - height[l]
                l += 1
            else:
                if height[r] >= r_max:
                    r_max = height[r]
                else:
                    water += r_max - height[r]
                r -= 1
        return water



# under tis not working code
        # l = 1
        # r= len(height)-1
        # max_l = height[0]
        # max_r = height[len(height)-1]
        # water = 0
        # while l < r:
        #     if height[l] > max_l:
        #         max_l = height[l]

        #     if height[r] > max_r:
        #         max_r = height[r]

        #     l+=1
        #     r-=1
        # for i in range(len(height)):
        #     val = min(max_l,max_r) - height[i]
        #     water += val
        # return water