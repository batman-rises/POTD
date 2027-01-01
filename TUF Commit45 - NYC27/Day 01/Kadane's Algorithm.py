class Solution:
    def maxSubArray(self, nums):
        maxi=-1e8

        n=len(nums)
        s=0
        for i in range(n):
            s+=nums[i]
            if s>maxi:
                maxi=s
            if s<0:
                s=0
        return maxi
        