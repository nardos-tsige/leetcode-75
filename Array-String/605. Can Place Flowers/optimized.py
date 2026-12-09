class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        if n == 0: 
            return True
        for i in range(len(flowerbed)):
            if flowerbed[i]== 0:
                left_ok = (i == 0) or (flowerbed[i - 1] == 0)
                right_ok = (i == len(flowerbed) - 1) or (flowerbed[i + 1] == 0)
                if left_ok and right_ok:
                    flowerbed[i] = 1
                    n -= 1
                    if n == 0:
                        return True
        return False
