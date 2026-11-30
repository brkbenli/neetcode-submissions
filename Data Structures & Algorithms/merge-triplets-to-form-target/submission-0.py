class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        
        l = r = m = False
        tripletsFiltered = []
        for i in range(len(triplets)):
            if triplets[i][0] > target[0]:
                continue
            if triplets[i][1] > target[1]:
                continue
            if triplets[i][2] > target[2]:
                continue
            tripletsFiltered.append(triplets[i])
                
        print(tripletsFiltered)

        for i in range(len(tripletsFiltered)):
            if tripletsFiltered[i][0] == target[0]:
                l = True
            if tripletsFiltered[i][1] == target[1]:
                m = True
            if tripletsFiltered[i][2] == target[2]:
                r = True

        return l and m and r
