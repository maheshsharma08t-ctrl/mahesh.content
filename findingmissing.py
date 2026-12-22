nums = [0,1]
nums.sort()
if nums[0] != 0:
      print("blah blah")
     
for i in range(len(nums)-1):
          if(nums[i+1]-nums[i]==1):
             continue
          else:
             print( nums[i+1]-1)

print(len(nums))
