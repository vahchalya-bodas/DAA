class Solution:
    def maximumSaleItems(self, items, budget):
        n = len(items)

        dp = [0] * (budget + 1)
        min_price = float('inf')

        for factor, price in items:
            min_price = min(min_price, price)

            count = 0
            for f, p in items:
                if f % factor == 0:
                    count += 1

            for j in range(budget, price - 1, -1):
                dp[j] = max(dp[j], dp[j - price] + count)

        ans = 0

        for i in range(budget + 1):
            ans = max(ans, dp[i] + (budget - i) // min_price)

        return ans