import math

class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:

        k_candidate = max(piles)
        koko_hours = 0

        while koko_hours <= h:

            step_koko_hours = 0
            for pile in piles:
                step_koko_hours += math.ceil(pile/k_candidate)
            
            if step_koko_hours <= h:
                k_candidate -= 1
            
            koko_hours = step_koko_hours
        
        return k_candidate


if __name__ == "__main__":
    s = Solution()
    piles = [3,6,7,11]
    h = 8
    
    result = s.minEatingSpeed(piles=piles, h=h)

    print(result)