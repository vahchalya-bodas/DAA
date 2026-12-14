class Solution:
    def minDeletion(self, s, k):
        from collections import Counter

        freq = Counter(s)

        # Number of characters we need to remove
        remove = len(freq) - k

        if remove <= 0:
            return 0

        # Remove characters with smallest frequencies first
        frequencies = sorted(freq.values())

        return sum(frequencies[:remove])