# Check if All Characters Have Equal Number of Occurrences
s = "aaabb"
dihh={}
for i in s:
    if i not in dihh:
           dihh[i]=1
    else:
            dihh[i]+=1
t=list(dihh.values())
for x in dihh:
      if(dihh[x]!=t[0]):
            print("false")
            break
else:
    print("true")
      
