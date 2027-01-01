class Solution:
    def majorityElementTwo(self, nums):
        cnt1=0
        cnt2=0
        n=len(nums)
        el1=None;el2=None
        for i in range(n):
            if(cnt1==0 and el2!=nums[i]):
                el1=nums[i]
                cnt1=1
            elif(cnt2==0 and el1!=nums[i]):
                el2=nums[i]
                cnt2=1
            elif(nums[i]==el1):
                cnt1+=1
            elif(nums[i]==el2):
                cnt2+=1
            else:
                cnt1-=1
                cnt2-=1
            
        x=0
        for i in range(n):
            if(nums[i]==el1):
                x+=1

        y=0
        for i in range(n):
            if(nums[i]==el2):
                y+=1
            
        ans=[]
        if(x>n//3):
            ans.append(el1)
        if(y>n//3):
            ans.append(el2)
            
        return sorted(ans)
        