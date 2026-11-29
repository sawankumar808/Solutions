class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #sabse phele muhje i se start kerke chalne hai 
        n=len(s)
        maxi=0
        
        for i in range(n):
            string=""
            count=0 #yha phir se ate reset ho jayge 
            for j in range(i,n):
                if s[j] not in string:#agr ch same nahi milta tab tak chlte rhe jasie hi same mile i ko j par dalde
                    string+=s[j]
                    count+=1 
                    maxi=max(maxi,count)    
                else:
                   break
        return maxi


        