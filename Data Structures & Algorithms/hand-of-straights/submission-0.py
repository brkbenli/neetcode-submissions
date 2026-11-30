class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        counter = Counter(hand)
        print(counter)
        if len(hand) % groupSize != 0:
            return False
        
        groups = len(hand) / groupSize
        for i in range(int(groups)):
            minVal = min(k for k in counter if counter[k] > 0)
            for j in range(minVal, minVal + groupSize):
                if j not in counter or counter[j] == 0:
                    return False

                counter[j] -= 1
        return True