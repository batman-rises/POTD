class Solution:
    def nextPermutation(self, nums):
        # Your code goes here
        ind=-1
        n=len(nums)
        for i in range(n-2,-1,-1):
            if(nums[i] < nums[i+1]):
                ind=i
                break
        if(ind != -1):
            for i in range(n-1,ind,-1):
                if(nums[i] > nums[ind]):
                    nums[i],nums[ind]=nums[ind],nums[i]
                    break
        
        nums[ind+1:] = reversed(nums[ind+1:]) # reversing the subarray after the index ind to get the next permutation
        return nums
        


