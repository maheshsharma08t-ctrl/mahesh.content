#Remove Duplicates from Sorted Array
nums = [1,1,2]
c=0

for i in range(len(nums)-1):
    for j in range(len(nums)-1,i,-1):
        if(nums[i]==nums[j] ):
            del nums[i]
            #nums.append("_")
for i in range(len(nums)):
    c+=1
print(c)
      
print(nums)
      