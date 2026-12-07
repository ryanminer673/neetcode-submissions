class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # twon poiter
        # if the sell pointer is less than teh buy than thats the new buy

        
        buy = 0
        best = 0

        for sell in range(len(prices)):
            
            while buy < sell and prices[buy] > prices[sell]:
                buy += 1

            best = max(prices[sell] - prices[buy], best)

        return best

        