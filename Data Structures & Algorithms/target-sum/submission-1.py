class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        
        
        memo = {}
        def recurse(i, currSum):
            if currSum == target and i == len(nums):
                return 1
            if i >= len(nums):
                return 0

            if (i, currSum) in memo:
                return memo[(i, currSum)]

            add = recurse(i + 1, currSum + nums[i])
            sub = recurse(i + 1, currSum - nums[i])

            res = add + sub
            memo[(i, currSum)] = res
            return res
        return recurse(0, 0)