class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        #agr kisi list ka ending bada hai kisi list ki starting se  to uss list ke ending mai starting ka ending dal do
        if not intervals:
            return []
        intervals.sort(key=lambda x: x[0])
        merged=[intervals[0]]

        for start, end in intervals[1:]:
            if start <= merged[-1][1]:
                merged[-1][1]= max(merged[-1][1], end)
            else:
                merged.append([start, end])
        return merged
        
      
       