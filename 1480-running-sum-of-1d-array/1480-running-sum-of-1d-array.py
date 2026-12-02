class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:

        count=0
        res=[]

        for i in nums:
            count+=i
            res.append(count)

        return res


        