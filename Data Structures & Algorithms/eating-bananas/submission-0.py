class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        left = 1
        right = 0

        minBananas = float("infinity")
        for i in range(len(piles)):
            right = max(right, piles[i])

        while left <= right:

            mid = (right + left) // 2

            hours = 0
            for i in range(len(piles)):
                    
                if mid >= piles[i]:
                    hours += 1
                else:
                    hours += -(-piles[i] // mid)

            if hours > h:
                left = mid + 1
            else:
                right = mid - 1
                minBananas = min(mid, minBananas)


        return minBananas

