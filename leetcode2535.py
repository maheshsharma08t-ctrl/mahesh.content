#2535. Difference Between Element Sum and Digit Sum of an Array
nums = [1,15,6,3]
sum=0
temp=0
sum1=0
for x in range(len(nums)):
            sum+=nums[x]
for i in range(len(nums)):
    if(nums[i]>9):
      while(nums[i]>0):
              temp=nums[i]%10
              sum1+=temp
              nums[i]//=10
    else:
        sum1+=nums[i]
        

            
print(sum1)         
print(sum)
print("final ans:",sum-sum1)