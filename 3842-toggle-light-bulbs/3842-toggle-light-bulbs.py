class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        result = set()

        for bulb in bulbs:
            if bulb in result:
                result.remove(bulb)
            else:
                result.add(bulb)

        return sorted(result)
        