s = "programming"
count=0
for i in range(len(s)-1):
    if  s[i] in 'aeiouAEIOU':
        count+=1
        
        print(s[i],end=" ")
print(count)
