class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left, right = 0, 1

        max_price = 0

        while right < len(prices):
            if prices[left] < prices[right]:
                price = prices[right] - prices[left]
                max_price = max(max_price, price)
            else:
                left = right
            right += 1
        
        return max_price