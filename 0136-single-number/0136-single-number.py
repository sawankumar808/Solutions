class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        ans=0
        for ch in nums:
            ans^=ch
        return ans
