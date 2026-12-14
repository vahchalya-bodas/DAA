class Solution:
    def kItemsWithMaximumSum(self, numOnes, numZeros, numNegOnes, k):
        total = 0

        # Take 1s first
        take = min(k, numOnes)
        total += take
        k -= take

        # Take 0s next
        take = min(k, numZeros)
        k -= take

        # Take -1s last
        take = min(k, numNegOnes)
        total -= take

        return total