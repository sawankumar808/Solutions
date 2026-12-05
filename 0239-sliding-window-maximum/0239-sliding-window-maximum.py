from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        if not nums or k == 0:
            return []

        dq = deque()  # indices store karega (values decreasing order mein)
        ans = []

        for i in range(len(nums)):
            # 1. Jo index window [i - k + 1 .. i] se baahar nikal gaya, use front se hatao
            while dq and dq[0] <= i - k:
                dq.popleft()

            # 2. Current element se chhote/barabar elements ke indices peeche se hatao
            while dq and nums[dq[-1]] <= nums[i]:
                dq.pop()

            dq.append(i)

            # 3. Jab kam se kam k elements process ho jaayein, tab current max record karo
            if i >= k - 1:
                ans.append(nums[dq[0]])

        return ans