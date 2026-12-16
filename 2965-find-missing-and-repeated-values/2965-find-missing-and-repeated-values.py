class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        n=len(grid)
        m=len(grid[0])
        result=[]
        nums=[]
        count=0
        for i in range(n):
            for j in range(m):
                count+=grid[i][j]
                #check karna hai ki phele hai sa nahi 
                if grid[i][j] in nums:
                    result.append(grid[i][j])
                nums.append(grid[i][j])
        #total sum hai or n num tak sum (n * (n + 1) // 2)
        s=n*m
        count-=result[0]
        result.append((s * (s + 1) // 2)-count)
        return result


        