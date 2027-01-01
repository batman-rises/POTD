class Solution:
    def maxProduct(self, nums):
        n=len(nums)
        pre=0;suf=0
        maxi=-1e8
        for i in range(n):
            if(pre==0):
                pre=1
            if(suf==0):
                suf=1
            pre=pre*nums[i]
            suf=suf*nums[n-1-i]
            maxi=max(maxi,max(pre,suf))

        return maxi
        