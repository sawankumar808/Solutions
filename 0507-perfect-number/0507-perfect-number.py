class Solution:
    def checkPerfectNumber(self, num: int) -> bool:
        if num <= 1:
            return False
        count=1
        i=2
        while i*i<=num:
            if num%i==0:
                count=count+i
                pair=num//i
                if pair!=i and pair!=num: #isme pair isliye use kiya hai kyu 1*28=28,2*14=28 first to upper ho bada wale pair air chek hota hai 
                    count+=pair
            i+=1
        return count==num
        