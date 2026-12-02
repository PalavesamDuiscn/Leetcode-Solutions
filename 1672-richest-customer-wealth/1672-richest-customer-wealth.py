class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:

        count=0

        for i in accounts:
            total=sum(i)
            if total>count:
                count=total
        return count 
        