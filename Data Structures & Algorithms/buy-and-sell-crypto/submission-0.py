class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        n = len(prices)
        best = 0
        if n == 1:
            return 0
        for r in range(n-1):
            while prices[r] < prices[l]:
                l += 1
            r+=1 
            best = max(best, prices[r]-prices[l])
        
        return best
