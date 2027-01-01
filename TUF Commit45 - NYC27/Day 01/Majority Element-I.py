class Solution:
    def majorityElement(self, nums):
        n=len(nums)
        cnt=0
        for i in range(n):
            if cnt==0:
                elm=nums[i]
            if elm==nums[i]:
                cnt+=1
            else:
                cnt-=1
        
        cnt2=0
        for i in range(n):
            if(nums[i]==elm):
                cnt2+=1

        if(cnt2 > n//2):
            return elm
        else:
            return -1
        