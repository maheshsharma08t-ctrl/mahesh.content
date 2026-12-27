s="loveleetcode"

for i in range(len(s)):
    count=0
    

    for j in range(len(s)):

        if(s[i]==s[j] and i!=j):
                   count+=1
                   break
    if(count==0):
        print(i)
        break
else:
    print(-1)