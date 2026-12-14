class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = curMax = curMin = nums[0]

        for num in nums[1:]:
            candidates = (num, num * curMax, num * curMin)
            curMax,curMin = max(candidates), min(candidates)
            res = max(res, curMax)

        return res