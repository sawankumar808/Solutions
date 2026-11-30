class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n=len(nums)
        left=[1]*n
        right=[1]*n
        ans=[1]*n

        for i in range(1,n):
            left[i]=left[i-1]*nums[i-1] #isme hume i se left tak ka sab ka multiple nikala
        for i in range(n-2,-1,-1):#isme i se right tak ka sab ka multiply nikala
            right[i]=right[i+1]*nums[i+1] 
        
        for i in range(n): #or phir humne dono ko multiple kar diya 
            ans[i]=left[i]*right[i]
        return ans

        