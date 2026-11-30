class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        target = sum(nums)
        if target % 2 == 1:
            return False

        target = target / 2
        memo = {}
        def recurse(i, currSum):
            if i == len(nums) or currSum > target:
                return False
            if currSum == target:
                return True

            if (i, currSum) in memo:
                return memo[(i, currSum)]

            take = recurse(i + 1, currSum + nums[i])
            skip = recurse(i + 1, currSum)

            res = take or skip
            memo[(i, currSum)] = res
            return res
        return recurse(0, 0)