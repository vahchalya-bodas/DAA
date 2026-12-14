class Solution:
    def maxDistance(self, colors):
        n = len(colors)
        ans = 0

        # Check first house with other houses
        for i in range(1, n):
            if colors[i] != colors[0]:
                ans = max(ans, i)

        # Check last house with other houses
        for i in range(n - 2, -1, -1):
            if colors[i] != colors[n - 1]:
                ans = max(ans, n - 1 - i)

        return ans