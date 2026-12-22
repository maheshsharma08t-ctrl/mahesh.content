nums = [4,1,2,1,2]
dihh={}
        
for i in nums:
        if i in dihh:
                dihh[i]+=1
        else :
                dihh[i]=1
for i in dihh:
     if (dihh[i]==1):
        print(i)

#print(dihh)
