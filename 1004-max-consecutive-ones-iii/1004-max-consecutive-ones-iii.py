class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        #slinding window le kar chal rhe hai hum 
        left=0
        zeros=0
        maxi=0

        for i in range(len(nums)):
            if nums[i]==0:#agr 0 mila to plus one kardo ek
                zeros+=1

            while zeros>k:#jab tak chalo jabtak zeros bade hai k limit se
                if nums[left]==0: #agr index 0 se last index par  zero mila to loop mai jao
                    zeros-=1 #zero minus krdo 
                left+=1# left aage badathe raho yha se ab ek nayi sliding window banegi left se i tak
            maxi=max(maxi, i-left+1) #yha par i index minus kardo left + 1 tak maxi length hai
        return maxi


        

                

        