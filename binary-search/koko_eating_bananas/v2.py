import math

class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:

        left = 1
        right = max(piles)
        result = right

        while left <= right:

            mid = (left + right) // 2
            step_hours = 0
            for pile in piles:
                step_hours += math.ceil(pile/mid)

            if step_hours <= h:
                result = min(result, mid)
                right = mid - 1
            else:
                left = mid + 1
        return result




if __name__ == "__main__":
    s = Solution()
    piles = [3,6,7,11]
    h = 8
    
    result = s.minEatingSpeed(piles=piles, h=h)

    print(result)