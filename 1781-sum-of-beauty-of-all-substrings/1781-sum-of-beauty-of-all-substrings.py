class Solution:
    def beautySum(self, s: str) -> int:
        total=0
        for i in range(len(s)):
            freq={}  # reset ho rahi hai kyu ki i se ek nayi substring hoti hai vo pichle word chod kar naye words par ate hai phir vha se age nayi   
            for j in range(i,len(s)):#i se aage tak ki substring ki freq 
                ch=s[j]
                freq[ch]=freq.get(ch, 0)+1
                vals=freq.values()
                total+=max(vals)-min(vals)
        return total
        