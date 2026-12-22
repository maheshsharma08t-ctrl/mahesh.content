nums = [2,2,8,8,8,2,2,9,9,9,9,9,9]
dihh={}
max=0
ans=0
for i in nums:
    if i in dihh:
        dihh[i]+=1
    else:
        dihh[i]=1
for x in dihh:
    if(dihh[x]>max):
        max=dihh[x]
        ans=x

        
print(ans)
print(max)
print(dihh)