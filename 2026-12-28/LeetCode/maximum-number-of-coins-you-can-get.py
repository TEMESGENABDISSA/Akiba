
class Solution(object):
    def maxCoins(self, piles):
        piles.sort(reverse=True)

        total = 0
        n = len(piles) // 3

        for i in range(1, 2 * n, 2):
            total += piles[i]

        return total
