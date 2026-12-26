class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        arr = [0] * 101
        for bulb in bulbs:
            arr[bulb] ^= 1
        return [i for i in range(1, 101) if arr[i]]