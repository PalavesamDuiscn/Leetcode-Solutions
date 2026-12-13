class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        res=[]

        for i in accounts:
            count=0
            for j in i:
                count+=j
                res.append(count)
        return max(res)



        
        