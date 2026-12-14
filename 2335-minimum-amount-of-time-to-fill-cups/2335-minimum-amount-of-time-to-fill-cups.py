class Solution:
    def fillCups(self, amount):
        total = sum(amount)
        largest = max(amount)

        return max(largest, (total + 1) // 2)