class Solution:
    def reverseBits(self, n: int) -> int:
        
        binStr = bin(n)
        binStr = binStr[2:]
        print(binStr)
        binarr = ['0'] * (32 - len(binStr))
        print(binarr)
        for i in range(len(binStr)):
            binarr.insert(0, binStr[i])
        binStr = "".join(binarr)
        return int(binStr, 2)