class Solution(object):
    def minEatingSpeed(self, piles, h):
        """
        :type piles: List[int]
        :type h: int
        :rtype: int
        """
        
        # k = 1
        # while True:
        #     count = 0
        #     for n in piles:
                
        #         if n%k == 0:
        #             need = n//k
        #         else:
        #             need = ( n // k ) + 1
        #         # or also calculate need using this formula
        #         # need = ( k + n - 1) // k
        #         count += need
        #     if count <= h:
        #         return k
        #     k += 1

        l = 1
        r = max(piles)
        while l < r:
            mid = (l+r)//2
            hours = 0
            for n in piles:
                hours += (n + mid -1)//mid
            if hours > h:
                l = mid + 1
            else:
                r = mid 
        return l
        