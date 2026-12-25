class Solution:
    def numberOfChild(self, n: int, k: int) -> int:
        
        cycle=2*(n-1)
        reminder=k%cycle
        if reminder<n:
            return reminder
        return cycle-reminder

        
        