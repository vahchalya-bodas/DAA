class Solution:
    def minTimeToType(self, word):
        current = 'a'
        total = 0

        for ch in word:
            distance = abs(ord(ch) - ord(current))

            # Shortest distance around the circle
            move = min(distance, 26 - distance)

            total += move + 1  # +1 for typing

            current = ch

        return total