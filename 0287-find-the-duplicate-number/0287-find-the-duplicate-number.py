class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        seen=set()
        for ch in nums:
            if ch in seen:
                return ch
            seen.add(ch)
        