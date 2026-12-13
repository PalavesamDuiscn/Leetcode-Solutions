class Solution:
    def largestAltitude(self, gain: list[int]) -> int:

        res=0
        count=0

        for i in gain:
            count+=i
            res=max(res,count)
        return res
        