class Solution:
    def maxProfit(self, prices: List[int]) -> int:
      best=0
      for i in range(len(prices)):
        for j in range(i+1,len(prices)):
            profit = prices[j] - prices[i]
            best = max(best, profit)
      return best # just simple caould be done faster by sorting but then would require teh reverse index of the elememt 
