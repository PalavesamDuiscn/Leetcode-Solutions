class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        res=0

        for i in accounts:
            count=0
            for j in i:
                count+=j
                res=max(res,count)
        return res



        
        