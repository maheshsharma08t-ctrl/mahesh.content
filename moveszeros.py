nums = [0, 1, 0, 3, 12]
for i in range(len(nums)-1):
        for j in range(i+1,len(nums)):
            if(nums[j]!=0 and nums[i]==0):
                temp=nums[i]
                nums[i]=nums[j]
                nums[j]=temp
          
print(nums)
                