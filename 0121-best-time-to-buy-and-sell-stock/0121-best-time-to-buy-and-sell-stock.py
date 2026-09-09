class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        # profit = 0
        # for i in range(len(prices)):
        #     for j in range(i+1,len(prices)):
        #         if not j  > i:
        #             continue
        #         p = prices[j]-prices[i]
        #         profit = max(profit,p)
        # return profit

        max_p = 0 
        min_price = prices[0]
        for p in prices:
            if p < min_price:
                min_price = p
            profit = p - min_price
            max_p = max(max_p,profit)
        return max_p

        