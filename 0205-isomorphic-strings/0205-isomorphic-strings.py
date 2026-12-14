class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        smapt={}
        tmaps={}

        #muhje ye dekhna hai ki s kis se map hai  
        for c1, c2 in zip(s,t):
            if c1 in smapt and smapt[c1]!=c2:#agr c1  dic mai hai and dic mai uss ch ke qual nahi c2 ka ch
                return False #return Fasle
            if c2 in tmaps and tmaps[c2]!=c1:#agr c2 is tmaps dic mai hai and uss dic mai c2 ka ch = nahi hai c1 ke
                return False
            smapt[c1]=c2#map kardo c1 se c2 ko 
            tmaps[c2]=c1#map kardo c2 ko c1 se

        return True