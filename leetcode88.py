#Merge Sorted Array
nums1 = [1,2,3,0,0,0]
y=[]
m = 3
nums2 = [2,5,6]
n = 3
for i in range(m):
    y.append(nums1[i])
for j in range(n):
    y.append(nums2[j])
        
y.sort()   
nums1[:]=y   
print(nums1)